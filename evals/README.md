# Evals

Test prompts for the two skills, the files they need, and a mechanical grader. Nothing here is installed with a skill.

```
evals/<skill>/evals.json      prompts, input files and assertions
evals/<skill>/files/          the inputs a prompt refers to
evals/<skill>/triggers.json   queries that should and should not load the skill
evals/grade.py                grades the outputs of a run
```

## The cases

| Skill | Case | What it tests |
| --- | --- | --- |
| native | `multiplatform-design` | A navigation plan for iPhone, iPhone Duo, iPad, Mac and Watch |
| native | `hig-review` | Review of a SwiftUI file with many seeded problems |
| native | `touch-mac-and-duo-toolbars` | 2026 guidance: touch on the Mac, iPhone Duo toolbars and their SwiftUI APIs |
| native | `focused-review` | Review of a mostly correct file: seven seeded problems and four correct decoys |
| web | `recipe-app-shell` | Build a page that behaves like an iPhone app |
| web | `hig-review` | Review of a page with many seeded problems |
| web | `focused-review` | Review of a page that already passed an accessibility pass: twelve seeded problems and correct decoys |
| web | `theme-fix` | Fix a stylesheet; the grader computes contrast from the tokens in the output |

The first two cases of each skill are easy for a current model without the skill. They are kept as regression checks. The other two were added to separate the skill from the baseline: they depend on guidance from 2026, on precision (not flagging what is correct), or on output that can be measured.

## Running a case

Give an agent the prompt from `evals.json` and its input files, once with the skill and once without. For the run with the skill, tell the agent to read and follow `skills/<skill>/SKILL.md`. For the run without, keep the agent out of this repository. Save what each produces here:

```
workspaces/<skill>-workspace/iteration-N/eval-<id>-<name>/<with_skill|without_skill>/run-<n>/outputs/
```

Then grade the iteration:

```bash
python3 evals/grade.py workspaces/apple-hig-native-workspace/iteration-2
```

It prints each run's score and the assertions that failed, and writes a `grading.json` beside each `outputs` folder. This is the layout the `skill-creator` skill uses, so its benchmark viewer reads the results as they are.

## How the grader decides

- **Cues in one finding.** A review is split at headings, list items and table rows. "Flags X" passes only when the cues for X appear together in one piece, not somewhere in the document.
- **Decoys.** "Does not flag Y" fails when a finding's title names something the file does correctly.
- **Structure.** Built pages are parsed: the viewport tag, whether a `-apple-system-body` rule is limited to touch devices.
- **Measured contrast.** For `theme-fix` the grader reads the output's custom properties in light and dark and computes each ratio.

It does not judge whether the advice is well argued or the severity fair, and a pattern can pass on a paraphrase that misses the point. Read the outputs when a score is surprising. `scripts/check.py` fails if the assertions in `evals.json` and the suites in `grade.py` differ.

## Trigger queries

`triggers.json` holds 22 queries per skill: 12 that should load it and 10 that should not, including near misses (a web task phrased like a native one, Material Design, release scripts, a Swift bug with no design question). Use them with the description optimizer in `skill-creator`, or read them when editing a description. Both descriptions are within 60 characters of the 1,024 limit, so a new phrase means removing another.

## Results

One run per configuration, so these show whether a case can tell the two apart, not how often.

**2026-12-25, `claude-fable-5-2`, the two newer cases per skill.** Each agent had web access and the Xcode 27.3 SDK.

| Skill | Case | With skill | Without |
| --- | --- | --- | --- |
| native | `touch-mac-and-duo-toolbars` | 12/12 | 12/12 |
| native | `focused-review` | 12/12 | 12/12 |
| web | `focused-review` | 16/16 | 14/16 |
| web | `theme-fix` | 11/11 | 11/11 |

The baseline missed the full-width hairline tab bar and the missing Reduce Transparency fallback in the web review. Everything else it found by its own research: 60 tool calls on the toolbar plan against 55 with the skill, and no consistent difference in tokens or time across the four cases. On this model, with these tools, the skill did not change the mechanical score in three of four cases.

Two things limit what that says. The baseline was not clean: the agents ran in a session with other design and SwiftUI skills installed and may have used them. And after reading the outputs, three grader patterns were widened, the focus assertion was reworded to name the real defect, and one decoy in `NotesView.swift` was corrected (its dialog had a real plural bug, which the baseline reported). The scores above are from the corrected grader.

**The two original cases**, outputs stored from the first benchmark (model not recorded), regraded with the current grader: native 12/12 and 22/22 with the skill, 11/12 and 21/22 without; web 20/20 and 28/28 both ways.

A run also found a gap in the skill itself: the web review noted that Safari does not support `prefers-reduced-transparency`. The skill now says so.
