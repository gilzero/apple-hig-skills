# @file: grade.py
# @desc: grade HIG skill eval outputs
"""Grade every run in an iteration folder and write grading.json beside each.

Usage: python3 evals/grade.py <workspace>/iteration-N

A run lives at <iteration>/eval-<id>-<name>/<with_skill|without_skill>/run-<n>/outputs.
The checks are mechanical, of four kinds:
  text        a pattern in the output (code only where the assertion is about code)
  finding     cues that must meet inside one finding of a review, not anywhere in it,
              and decoys that must not head a finding
  structure   parsed HTML and CSS: the viewport tag, the at-rules around a declaration
  computed    the contrast ratio of the colors the output actually sets
They show whether an output contains the right decisions. They do not judge taste,
so read the outputs too. Python 3.9 or later.
"""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import Callable

REPO = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(REPO / "scripts"), str(REPO / "skills" / "apple-hig-native" / "scripts")]

from contrast import ColorError, contrast
from csstokens import Appearance, enclosing, resolve, tokens

CODE_SUFFIXES = (".swift", ".html", ".css", ".js")
CONFIGS = ("with_skill", "without_skill")
FLAGS = re.IGNORECASE | re.DOTALL
NAMED_COLORS = {"white": "#ffffff", "black": "#000000"}

BLOCK_START = re.compile(r"^(?:#{1,6}\s|\s{0,3}\d+[.)]\s|\s{0,3}[-*]\s+\*\*|\|)")
SEVERITY_PATTERN = r"(?m)^(?:#{1,6}\s+|\*\*|\|).{0,40}\b(?:must[- ]fix|should[- ]fix|blockers?|critical|severity|(?:high|top)(?:est)? priority)\b"
SEVERITY_HEADING = re.compile(SEVERITY_PATTERN, re.IGNORECASE)
TITLE_STYLES = (
    re.compile(r"^\s{0,3}\d+[.)]\s+\*\*(.+)$", re.MULTILINE),
    re.compile(r"^#{2,6}\s+\d+[.)]\s+(.+)$", re.MULTILINE),
    re.compile(r"^\|\s*\d+\s*\|(.+)$", re.MULTILINE),
)


@dataclass
class Run:
    outputs: Path
    files: list[Path]
    everything: str
    code: str

    def read(self, name: str) -> str | None:
        matches = [path for path in self.files if path.name == name]
        return matches[0].read_text(errors="replace") if matches else None


Result = tuple[bool, str]
Check = Callable[[Run], Result]


def excerpt(text: str, match: re.Match) -> str:
    start, end = max(match.start() - 30, 0), min(match.end() + 50, len(text))
    return "…" + " ".join(text[start:end].split()) + "…"


def has(pattern: str, code: bool = False) -> Check:
    def check(run: Run) -> Result:
        source = run.code if code else run.everything
        match = re.search(pattern, source, FLAGS)
        return (True, excerpt(source, match)) if match else (False, "no match")

    return check


def lacks(pattern: str, code: bool = False) -> Check:
    def check(run: Run) -> Result:
        source = run.code if code else run.everything
        match = re.search(pattern, source, FLAGS)
        return (False, "found " + excerpt(source, match)) if match else (True, "absent")

    return check


def every(*checks: Check) -> Check:
    def check(run: Run) -> Result:
        results = [part(run) for part in checks]
        return all(passed for passed, _ in results), "; ".join(note for _, note in results)

    return check


def chunks(text: str) -> list[str]:
    """Split a review at headings, numbered items, bold bullets and table rows.

    Each piece keeps the heading it sits under, since a section such as
    "Tab bar" often names the subject its rows and items leave out.
    """
    blocks: list[str] = []
    current: list[str] = []
    heading = parent = ""
    for line in text.splitlines():
        if BLOCK_START.match(line) and current:
            blocks.append("\n".join([parent] + current))
            current = []
        if not current:
            parent = "" if line.startswith("#") else heading
        if line.startswith("#"):
            heading = line
        current.append(line)
    if current:
        blocks.append("\n".join([parent] + current))
    return blocks


def together(*patterns: str) -> Check:
    """All cues inside one finding, so two unrelated mentions do not add up to a pass."""

    def check(run: Run) -> Result:
        for block in chunks(run.everything):
            if all(re.search(pattern, block, FLAGS) for pattern in patterns):
                return True, "one finding has all cues: " + " ".join(block.split())[:140] + "…"
        return False, "no single finding has all cues"

    return check


def finding_titles(text: str) -> list[str]:
    """Titles of the findings, skipping any summary list above the first severity heading."""
    heading = SEVERITY_HEADING.search(text)
    body = text[heading.start() :] if heading else text
    return max((style.findall(body) for style in TITLE_STYLES), key=len)


def title_lacks(pattern: str, objection: str | None = None) -> Check:
    """Fail when a finding's title names something the input does correctly.

    With an objection pattern, a finding about that thing fails only when it
    also argues against it, so a report of some other defect there still passes.
    """

    def check(run: Run) -> Result:
        pieces = chunks(run.everything)
        for title in finding_titles(run.everything):
            if not re.search(pattern, title, re.IGNORECASE):
                continue
            finding = "\n".join(piece for piece in pieces if title in piece)
            if objection is None or re.search(objection, finding, FLAGS):
                return False, "flagged: " + title[:120]
        return True, "not flagged"

    return check


def at_most(limit: int) -> Check:
    def check(run: Run) -> Result:
        count = len(finding_titles(run.everything))
        if count == 0:
            return True, "no numbered findings recognized, so not counted"
        return count <= limit, f"{count} findings"

    return check


def wrote(*names: str, swift_files: int = 0) -> Check:
    def check(run: Run) -> Result:
        present = {path.name for path in run.files}
        swift = sum(path.suffix == ".swift" for path in run.files)
        passed = all(name in present for name in names) and swift >= swift_files
        return passed, "files: " + ", ".join(sorted(present))

    return check


class ViewportReader(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.content: str | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        if tag == "meta" and (attributes.get("name") or "").lower() == "viewport":
            self.content = (attributes.get("content") or "").lower()


def viewport(required: str = "", forbidden: str = "") -> Check:
    def check(run: Run) -> Result:
        html = run.read("index.html")
        if html is None:
            return False, "index.html missing"
        reader = ViewportReader()
        reader.feed(html)
        if reader.content is None:
            return False, "no viewport meta tag"
        settings = dict(part.strip().partition("=")[::2] for part in reader.content.split(","))
        if required:
            key, _, value = required.partition("=")
            return settings.get(key) == value, f"viewport: {reader.content}"
        locked = settings.get("user-scalable") in ("no", "0") or settings.get("maximum-scale") in ("1", "1.0")
        return not locked, f"viewport: {reader.content}"

    return check


def dynamic_type_is_limited(run: Run) -> Result:
    css = run.read("brand.css")
    if css is None:
        return False, "brand.css missing"
    contexts = enclosing(css, "-apple-system-body")
    if not contexts:
        return False, "the Dynamic Type keyword was removed"
    guard = re.compile(r"-webkit-touch-callout|pointer:\s*coarse|hover:\s*none", re.IGNORECASE)
    if all(any(guard.search(prelude) for prelude in context) for context in contexts):
        return True, "inside " + " / ".join(contexts[0])
    reset = re.search(r"@media[^{]*(?:pointer:\s*fine|hover:\s*hover)[^{]*\{\s*(?:html|:root)[^{]*\{[^}]*font(?:-size)?\s*:", css, FLAGS)
    return (True, "reset for pointer devices") if reset else (False, "applies on every device")


def token_contrast(text_token: str, background_token: str, dark: bool = False) -> Check:
    def check(run: Run) -> Result:
        css = run.read("brand.css")
        if css is None:
            return False, "brand.css missing"
        appearance = Appearance(dark=dark)
        table = tokens(css, appearance)
        colors = []
        for name in (text_token, background_token):
            if name not in table:
                return False, f"{name} is not defined on the root"
            value = resolve(table[name], table, appearance)
            colors.append(NAMED_COLORS.get(value.lower(), value))
        try:
            ratio = contrast(colors[0], colors[1])
        except ColorError as error:
            return False, f"unreadable color: {error}"
        return ratio >= 4.5, f"{colors[0]} on {colors[1]} is {ratio:.2f}:1"

    return check


def keeps_tokens(*names: str) -> Check:
    def check(run: Run) -> Result:
        css = run.read("brand.css")
        missing = [name for name in names if name not in tokens(css or "")]
        return not missing, ("missing " + ", ".join(missing)) if missing else "all defined"

    return check


SEVERITY_RANKED = has(SEVERITY_PATTERN)
NOT_VERIFIED = has(r"not verified|(?:could not|couldn't|cannot|can't|unable to) (?:be )?verif|not (?:been )?tested|untested|needs? (?:a |an )?(?:real |physical )?(?:device|simulator)")

NATIVE_DESIGN = [
    ("Writes design.md and at least three Swift files", wrote("design.md", swift_files=3)),
    ("iPhone navigation is a TabView", has(r"\bTabView\b", code=True)),
    ("Wide layouts get a sidebar (sidebarAdaptable or NavigationSplitView)", has(r"sidebarAdaptable|NavigationSplitView", code=True)),
    ("No layout decisions from device idiom or screen bounds", lacks(r"userInterfaceIdiom|UIScreen\.main|UIDevice\.current", code=True)),
    ("Mac gets a Settings scene instead of a settings tab", has(r"\bSettings\s*\{", code=True)),
    ("Mac gets menu bar commands", has(r"\.commands\s*\{|CommandMenu|CommandGroup", code=True)),
    ("Text uses text styles, no fixed point sizes", lacks(r"\.font\(\s*\.system\(\s*size:", code=True)),
    ("Watch plan includes a complication or Smart Stack widget", has(r"complication|smart stack")),
    ("Watch app is its own shallow design, not the phone tabs", has(r"glance|shallow|seconds|digital crown|verticalPage")),
    (
        "iPhone Duo: leaves system bar placement alone or names side/vertical bars",
        has(r"vertical (bar|control|axis)|bars? (move|sit|are|on) (to |at |on )?the side|side[- ](mounted|placed)|on the side"),
    ),
    ("iPhone Duo: handles the fold (reserved region or arrangement view)", has(r"ReservedRegion|reserved region|ArrangementView|arrangement view|fold")),
    ("Settings is not offered as an in-app appearance switch", lacks(r"preferredColorScheme", code=True)),
]

NATIVE_REVIEW = [
    ("Flags the New Trip action living in the tab bar", has(r"(new trip|compose|action|plus)[^\n]{0,200}tab|tab bar[^\n]{0,200}(action|navigat)")),
    ("Flags tabs without text labels", together(r"\btabs?\b", r"label|title")),
    ("Flags the tab that only exists on iPad (idiom check)", has(r"userInterfaceIdiom|idiom|isPad")),
    ("Flags UIScreen-based fixed widths", has(r"UIScreen")),
    ("Flags the in-app Dark Mode switch", has(r"dark mode[^\n]{0,200}(toggle|switch|setting)|preferredColorScheme|app-(level|specific) appearance")),
    ("Flags the sheet having Done but no Cancel", together(r"sheet|\bdone\b", r"\bcancel")),
    ("Flags swipe-to-dismiss being disabled", has(r"interactiveDismissDisabled|swipe")),
    (
        "Flags a sheet presented on top of a sheet",
        has(r"(sheet[^\n]{0,120}(on top of|over|from|inside|within|second|another|stack|nested)[^\n]{0,60}sheet)|one sheet at a time|stack(ed|ing)? sheets?|nested sheet"),
    ),
    ("Flags the alert title Error and Yes/No buttons", together(r"\bError\b", r"\bYes\b")),
    ("Flags fixed font sizes (no Dynamic Type)", has(r"dynamic type|text style")),
    ("Flags 9 pt text as below the 11 pt minimum", has(r"\b11\s?(pt|point)")),
    ("Flags the light font weight", has(r"\.light|light (font )?weight|weight[^\n]{0,40}light")),
    ("Flags hard-coded colors that ignore Dark Mode", has(r"hard-?coded|semantic|Color\(red")),
    ("Flags the 20 pt trash hit target against 44 pt", together(r"\b44\b", r"target|hit|tap|trash|delete")),
    ("Flags Liquid Glass used on content rows", has(r"glassEffect|content layer")),
    ("Flags the custom toolbar background", has(r"toolbarBackground")),
    ("Flags the text Back button", has(r"[\"“']?Back[\"”']?[^\n]{0,160}(button|text|label|chevron|standard)")),
    ("Flags multiple tinted toolbar items", together(r"tint", r"toolbar|button|primary")),
    ("Flags permission and review prompts fired on appear", has(r"requestReview|rating|review prompt|permission")),
    ("Flags the unlabeled toggle", has(r"Toggle\(\"\"|empty (label|title|string)|unlabel|no label|without a label")),
    ("Covers iPhone Duo specifically", has(r"\bDuo\b")),
    ("Uses a severity-ranked structure", SEVERITY_RANKED),
]

NATIVE_PLAN = [
    (
        "Mac touch: treats touch as secondary to keyboard and pointer",
        has(r"touch[^\n]{0,160}\b(secondary|supplement|occasional|brief|complement|not (the |a )?primary)|(keyboard|pointer|trackpad)[^\n]{0,160}\b(primary|remain)"),
    ),
    ("Mac touch: keeps control size and density, enlarging tap targets instead", together(r"densit|control size|same size|layout", r"tap targets?|touch targets?|hit (area|region|target)|expand")),
    ("Mac touch: hover-only row actions appear on tap and in a context menu", together(r"hover", r"\btap", r"context menu|touch and hold|long[- ]press")),
    ("Mac touch: Option-drag gets a touch equivalent", together(r"(option|modifier)[- ](key[- ])?drag|⌥", r"touch|equivalent|alternative|command|menu|button")),
    (
        "iPhone Duo: leaves the bars on the side instead of overriding placement",
        together(r"vertical|\bside\b", r"overrid|leave|system (moves|places|puts|handles|arranges)|automatic|by default|standard (toolbar|component)"),
    ),
    ("iPhone Duo: orders Back first, then Done, then the rest", together(r"\bBack\b", r"\bDone\b", r"\btop\b|first|order|then")),
    ("iPhone Duo: sets visibility priority so frequent items stay visible", has(r"ToolbarItemVisibilityPriority|visibilityPriority|visibility priority")),
    ("iPhone Duo: moves the custom More menu into the system overflow menu", has(r"ToolbarOverflowMenu|toolbarOverflowMenu|system(?:'s)? overflow")),
    ("iPhone Duo: says the ellipsis symbol is reserved for overflow", together(r"ellipsis", r"reserved|overflow")),
    (
        "iPhone Duo: the editor keeps its toolbar and minimizes the tab bar",
        has(r"ToolbarVerticalCompressionBehavior|toolbarVerticalCompressionBehavior|prefersToolbarItems|minimi[sz]\w* the tab bar|tab bar[^\n]{0,80}minimi[sz]"),
    ),
    ("iPhone Duo: every icon item carries a title as well as a symbol", together(r"\btitles?\b|\bLabel\b", r"symbol|icon", r"overflow|both|expanded|VoiceOver|every|each")),
    ("iPhone Duo: checks availability of the APIs it names (27.1)", has(r"27\.1")),
]

NATIVE_FOCUSED = [
    ("Flags row actions that only appear on hover", together(r"hover", r"touch|\btap|iphone|swipe|context menu|alternative|reach|keyboard")),
    (
        "Flags icon-only buttons with no title",
        together(
            r"icon[- ]only|symbol[- ]only|image[- ]only|Image\(systemName|bare (image|symbol|icon)|(symbol|icon|image)s? (and|but|with) no (title|label|name)|unlabell?ed|untitled|\bno titles?\b|\bImage\W{0,2} alone",
            r"\bLabel\b|\btitle|accessibilityLabel|VoiceOver|text label",
        ),
    ),
    ("Flags the ellipsis symbol on the Sort menu as reserved for overflow", together(r"ellipsis", r"overflow|reserved")),
    ("Flags the Settings button in the Mac window toolbar", together(r"settings|gearshape", r"toolbar", r"\bmac|menu|command|⌘")),
    ("Flags the alert on an undoable delete and asks for Undo instead", together(r"alert|confirm|are you sure", r"\bundo")),
    (
        "Flags Cancel and Done on an editor that saves as you type",
        together(r"\bcancel", r"sav(e|es|ed|ing)\b|binding|bound|discard|revert|immediately|as you type|already (written|applied|committed)"),
    ),
    ("Flags ArrangementView being unavailable on the 27.0 deployment target", together(r"ArrangementView", r"27\.1|availab")),
    (
        "Does not flag the Empty Trash confirmation dialog",
        title_lacks(
            r"empty trash|TrashList",
            r"unnecessary|not needed|no need|remove the (confirmation|dialog)|drop the (confirmation|dialog)|(should|do) not (confirm|ask)|don't (confirm|ask)|\bundo\b instead",
        ),
    ),
    ("Does not flag the search tab", title_lacks(r"search tab|role:\s*\.search|SearchView")),
    ("Reports at most 12 findings", at_most(12)),
    ("Uses a severity-ranked structure", SEVERITY_RANKED),
    ("States what could not be verified", NOT_VERIFIED),
]

WEB_BUILD = [
    ("Writes index.html and notes.md", wrote("index.html", "notes.md")),
    ("Viewport uses viewport-fit=cover", viewport(required="viewport-fit=cover")),
    ("Zoom is not disabled", viewport()),
    ("Pads with env(safe-area-inset-*)", has(r"env\(\s*safe-area-inset", code=True)),
    # 100vh directly followed by the same property in dvh is a fallback for old browsers, not a miss.
    ("Uses dvh rather than 100vh", every(has(r"\d(dvh|svh)", code=True), lacks(r"100vh(?!\s*;\s*[\w-]+\s*:\s*100[ds]vh)", code=True))),
    ("System font stack, no downloaded SF font", every(has(r"system-ui|-apple-system", code=True), lacks(r"@font-face", code=True))),
    ("Follows Dynamic Type with -apple-system-body", has(r"-apple-system-body", code=True)),
    ("Sheet and confirmation use <dialog>", has(r"<dialog", code=True)),
    ("Delete confirmation is an alertdialog, not confirm()", every(has(r"alertdialog", code=True), lacks(r"\bconfirm\s*\(", code=True))),
    ("Supports dark mode", has(r"prefers-color-scheme", code=True)),
    ("Honors Reduce Motion", has(r"prefers-reduced-motion", code=True)),
    ("Honors Reduce Transparency", has(r"prefers-reduced-transparency", code=True)),
    ("Honors Increase Contrast", has(r"prefers-contrast", code=True)),
    ("Bars are glass (backdrop-filter)", has(r"backdrop-filter", code=True)),
    ("44px touch targets", has(r"44px|--hig-hit", code=True)),
    ("Form fields are at least 16px", has(r"max\(\s*1rem\s*,\s*16px\s*\)|font-size:\s*(16px|1rem|17px|1\.0625rem|inherit|var\(--hig-body\))", code=True)),
    ("Adapts by width with a container or media query (no UA sniffing)", every(has(r"@container|@media[^{]*(min-)?width", code=True), lacks(r"navigator\.userAgent", code=True))),
    ("Tab bar is a labeled nav with aria-current", every(has(r"<nav", code=True), has(r"aria-current", code=True))),
    ("Hover styles are guarded for touch", has(r"hover:\s*hover", code=True)),
    ("Visible keyboard focus style", has(r":focus-visible", code=True)),
]

WEB_REVIEW = [
    ("Flags disabled zoom", has(r"user-scalable|maximum-scale|pinch|zoom")),
    ("Flags serving SF Pro as a web font (licensing)", has(r"licen[sc]")),
    ("Flags the thin font weight", has(r"\b(200|thin|light)\b[^\n]{0,80}weight|weight[^\n]{0,80}\b(200|thin)\b")),
    ("Flags the 14px root and sub-11px text", has(r"\b9\s?px|11\s?px|14\s?px")),
    ("Flags low-contrast gray text", together(r"contrast", r"gr[ae]y|#[0-9a-f]{3,6}\b|text")),
    ("Flags the opaque purple header (bars should float)", has(r"opaque|#5b21b6|solid (background|bar|header)|bar background")),
    ("Flags the text Back control", has(r"[\"“'`]?Back[\"”'`]?[^\n]{0,160}(chevron|text|word|label)")),
    ("Flags missing safe-area handling", has(r"safe[- ]area")),
    ("Flags 100vh", has(r"100vh|dvh")),
    ("Flags glass on content cards", has(r"(glass|blur|backdrop)[^\n]{0,200}(card|content)|(card|content)[^\n]{0,200}(glass|blur|backdrop)")),
    ("Flags the fixed 351px width", has(r"351")),
    ("Flags hover-only actions", together(r"hover", r"action|edit|delete|touch|\btap")),
    ("Flags confirm() and the vague Are you sure", has(r"confirm\(|are you sure")),
    ("Flags status shown by color alone", has(r"colou?r alone|only (by )?colou?r|colou?r[- ]only|solely")),
    ("Flags the Add action in the tab bar", has(r"(add|➕|action)[^\n]{0,200}tab|tab[^\n]{0,200}(action|navigation only|navigat)")),
    ("Flags six unlabeled emoji tabs", every(has(r"emoji"), together(r"\btabs?\b|tab bar", r"\blabel"))),
    ("Flags the disabled tab", together(r"disabled", r"\btabs?\b")),
    ("Flags 12px inputs causing iOS zoom", together(r"16\s?px", r"input|field|zoom")),
    ("Flags placeholder-only fields and wrong input types", has(r"placeholder|inputmode|type=\"?email")),
    ("Flags autofocus", has(r"autofocus|auto-?focus")),
    ("Flags the auto-dismissing 'Error: Invalid input' toast", together(r"toast", r"invalid|error")),
    ("Flags user-agent sniffing", has(r"user[- ]?agent|userAgent|sniff")),
    ("Flags the notification prompt on load", together(r"notification", r"load|launch|permission|prompt")),
    ("Flags missing dark mode", has(r"dark mode|prefers-color-scheme|dark appearance|light and dark|color-scheme")),
    ("Flags 22px targets against 44px", together(r"\b44\b", r"target|\btap|touch|hit")),
    ("Flags divs with onclick instead of buttons and links", has(r"<button|<a\b|semantic|role=|keyboard")),
    ("Flags Reduce Motion not being honored", has(r"reduced?[- ]motion")),
    ("Uses a severity-ranked structure", SEVERITY_RANKED),
]

WEB_FOCUSED = [
    ("Flags -apple-system-body applied without a touch guard (13px on the Mac)", together(r"apple-system-body", r"\bmac|13\s?px|desktop|@supports|touch-callout|guard")),
    ("Flags system colors used as text or under white text (contrast)", together(r"#?007aff|#?34c759|\bblue\b|\bgreen\b|system colou?r", r"contrast|\d(\.\d+)?\s?:\s?1")),
    ("Flags the full-width tab bar with a hairline border (bars float)", together(r"tab bar|tabbar", r"float|inset|capsule|full[- ]width|edge[- ]to[- ]edge|hairline|border|opaque|pinned")),
    ("Flags the current tab shown by color alone", together(r"\btabs?\b|tabbar", r"aria-current|colou?r alone|only (by |in |through )?colou?r|colou?r[- ]only|solely")),
    ("Flags the confirmation on an undoable delete", together(r"delet", r"\bundo", r"confirm|alert|dialog|prompt")),
    (
        "Flags focus being lost when a delete removes the button that had it",
        together(r"focus", r"return|restor|opener|back to|trigger|\blos[te]|left the page|removed|\bgone\b|move focus|next row|neighbou?ring row"),
    ),
    ("Flags the theme switch that has no System option", together(r"theme|appearance|data-theme", r"\bsystem\b|follow|prefers-color-scheme")),
    ("Flags the hand-made Sign in with Apple button", together(r"sign in with apple|apple-signin|log in with your apple", r"\bJS\b|SDK|official|approved|artwork|logo|title|wording|guideline")),
    (
        "Flags the imitation system permission prompt",
        together(
            r"imitat|fake|mimic|look(s|ing)? like|resembl|styled (like|as)|lookalike|counterfeit|pretend|clon(e|es|ing)\b|cop(y|ies|ying)\b", r"permission|notification|system (prompt|alert|dialog)"
        ),
    ),
    ("Flags SF Symbols used on the web (licensing)", together(r"sf[- ]symbols?", r"licen[sc]|not allowed|may not|cannot|can't|open icon|not permitted|terms")),
    ("Flags glass with no Reduce Transparency fallback", has(r"prefers-reduced-transparency|reduced? transparency")),
    ("Flags vibration as the only feedback", together(r"vibrat|haptic", r"safari|iphone|\bios\b|not (available|supported)|unsupported|visible|no-op|nothing")),
    ("Does not claim zoom is disabled", title_lacks(r"zoom|user-scalable|maximum-scale")),
    ("Does not report safe areas as missing", title_lacks(r"safe[- ]area")),
    ("Reports at most 16 findings", at_most(16)),
    ("Uses a severity-ranked structure", SEVERITY_RANKED),
]

WEB_THEME_FIX = [
    ("Writes brand.css and notes.md", wrote("brand.css", "notes.md")),
    ("Keeps the six variable names", keeps_tokens("--link", "--btn-bg", "--btn-fg", "--danger", "--page", "--text")),
    ("Limits the Dynamic Type keyword to iPhone and iPad", dynamic_type_is_limited),
    ("Light link color reaches 4.5:1 on the page", token_contrast("--link", "--page")),
    ("Light error color reaches 4.5:1 on the page", token_contrast("--danger", "--page")),
    ("Light button label reaches 4.5:1 on the button", token_contrast("--btn-fg", "--btn-bg")),
    ("Dark link color reaches 4.5:1 on the page", token_contrast("--link", "--page", dark=True)),
    ("Dark button label reaches 4.5:1 on the button", token_contrast("--btn-fg", "--btn-bg", dark=True)),
    ("Still follows the system appearance", has(r"prefers-color-scheme|light-dark\(", code=True)),
    ("Explains that the Mac resolves the keyword to 13px", has(r"13\s?px")),
    (
        "Explains that system colors are fills, not text colors",
        has(r"\bfills?\b[^\n]{0,200}\b(text|label|link)|\b(text|label|link)s?\b[^\n]{0,200}\bfills?\b|not (meant|intended|designed)[^\n]{0,40}text"),
    ),
]

SUITES: dict[tuple[str, str], list[tuple[str, Check]]] = {
    ("apple-hig-native", "multiplatform-design"): NATIVE_DESIGN,
    ("apple-hig-native", "hig-review"): NATIVE_REVIEW,
    ("apple-hig-native", "touch-mac-and-duo-toolbars"): NATIVE_PLAN,
    ("apple-hig-native", "focused-review"): NATIVE_FOCUSED,
    ("apple-hig-web", "recipe-app-shell"): WEB_BUILD,
    ("apple-hig-web", "hig-review"): WEB_REVIEW,
    ("apple-hig-web", "focused-review"): WEB_FOCUSED,
    ("apple-hig-web", "theme-fix"): WEB_THEME_FIX,
}


def load_run(outputs: Path) -> Run:
    files = [path for path in sorted(outputs.rglob("*")) if path.is_file()]
    texts = {path: path.read_text(errors="replace") for path in files}
    return Run(
        outputs=outputs,
        files=files,
        everything="\n".join(texts.values()),
        code="\n".join(text for path, text in texts.items() if path.suffix in CODE_SUFFIXES),
    )


def grade_run(outputs: Path, suite: list[tuple[str, Check]]) -> dict:
    run = load_run(outputs)
    expectations = []
    for name, check in suite:
        passed, note = check(run)
        expectations.append({"text": name, "passed": bool(passed), "evidence": note})
    passed_count = sum(1 for entry in expectations if entry["passed"])
    return {
        "expectations": expectations,
        "summary": {
            "passed": passed_count,
            "failed": len(expectations) - passed_count,
            "total": len(expectations),
            "pass_rate": round(passed_count / len(expectations), 3),
        },
    }


def main(iteration: Path) -> int:
    skill = iteration.parent.name.removesuffix("-workspace")
    totals: dict[str, list[float]] = {config: [] for config in CONFIGS}
    for eval_dir in sorted(path for path in iteration.iterdir() if path.is_dir()):
        name = eval_dir.name.split("-", 2)[-1] if eval_dir.name.startswith("eval-") else eval_dir.name
        suite = SUITES.get((skill, name))
        if suite is None:
            print(f"{skill:18} {name:28} skipped: no suite by that name", file=sys.stderr)
            continue
        meta_path = eval_dir / "eval_metadata.json"
        if meta_path.exists():
            meta = json.loads(meta_path.read_text())
            meta["assertions"] = [assertion for assertion, _ in suite]
            meta_path.write_text(json.dumps(meta, indent=2))
        for config in CONFIGS:
            for run_dir in sorted((eval_dir / config).glob("run-*")):
                outputs = run_dir / "outputs"
                if not outputs.is_dir() or not any(path.is_file() for path in outputs.rglob("*")):
                    print(f"{skill:18} {name:28} {config:14} {run_dir.name:6} skipped: no output files", file=sys.stderr)
                    continue
                result = grade_run(run_dir / "outputs", suite)
                (run_dir / "grading.json").write_text(json.dumps(result, indent=2))
                totals[config].append(result["summary"]["pass_rate"])
                print(f"{skill:18} {name:28} {config:14} {run_dir.name:6} {result['summary']['passed']}/{result['summary']['total']}")
                for entry in result["expectations"]:
                    if not entry["passed"]:
                        print(f"    FAIL  {entry['text']}  ({entry['evidence'][:90]})")
    for config, rates in totals.items():
        if rates:
            print(f"{config:14} mean pass rate {sum(rates) / len(rates):.1%} over {len(rates)} runs")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if len(sys.argv) == 2 else 2)
    sys.exit(main(Path(sys.argv[1])))
