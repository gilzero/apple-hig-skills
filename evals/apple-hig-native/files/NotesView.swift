// @file: NotesView.swift
// @desc: notes list and editor for Margin
// Deployment targets: iOS 27.0, iPadOS 27.0, macOS 27.0
import SwiftUI

struct Note: Identifiable, Hashable {
    let id = UUID()
    var title: String
    var text: String
    var isPinned = false
}

@Observable
final class NoteStore {
    var notes: [Note] = []
    var trash: [Note] = []

    func delete(_ note: Note, undoManager: UndoManager?) {
        notes.removeAll { $0.id == note.id }
        trash.append(note)
        undoManager?.registerUndo(withTarget: self) { store in
            store.trash.removeAll { $0.id == note.id }
            store.notes.append(note)
        }
        undoManager?.setActionName("Delete Note")
    }

    func togglePin(_ note: Note) {
        guard let index = notes.firstIndex(of: note) else { return }
        notes[index].isPinned.toggle()
    }

    func emptyTrash() {
        trash.removeAll()
    }

    func binding(for note: Note) -> Binding<Note> {
        Binding(
            get: { self.notes.first { $0.id == note.id } ?? note },
            set: { updated in
                guard let index = self.notes.firstIndex(where: { $0.id == note.id }) else { return }
                self.notes[index] = updated
            }
        )
    }
}

struct RootView: View {
    @State private var store = NoteStore()

    var body: some View {
        TabView {
            Tab("Notes", systemImage: "note.text") {
                NotesList(store: store)
            }
            Tab("Trash", systemImage: "trash") {
                TrashList(store: store)
            }
            Tab(role: .search) {
                SearchView(store: store)
            }
        }
        .tabViewStyle(.sidebarAdaptable)
    }
}

enum SortOrder: String, CaseIterable {
    case edited = "Date Edited"
    case created = "Date Created"
    case title = "Title"
}

struct NotesList: View {
    @Bindable var store: NoteStore
    @Environment(\.undoManager) private var undoManager
    @Environment(\.openSettings) private var openSettings
    @State private var hoveredNoteID: Note.ID?
    @State private var noteAwaitingDelete: Note?
    @State private var editedNote: Note?
    @State private var sortOrder = SortOrder.edited

    var body: some View {
        NavigationStack {
            List(store.notes) { note in
                HStack {
                    Button {
                        editedNote = note
                    } label: {
                        VStack(alignment: .leading) {
                            Text(note.title).font(.headline)
                            Text(note.text).font(.subheadline).foregroundStyle(.secondary).lineLimit(2)
                        }
                    }
                    .buttonStyle(.plain)
                    Spacer()
                    if hoveredNoteID == note.id {
                        Button { store.togglePin(note) } label: { Image(systemName: note.isPinned ? "pin.slash" : "pin") }
                        Button { noteAwaitingDelete = note } label: { Image(systemName: "trash") }
                    }
                }
                .onHover { isInside in hoveredNoteID = isInside ? note.id : nil }
            }
            .navigationTitle("Notes")
            .toolbar {
                ToolbarItem(placement: .primaryAction) {
                    Button {
                        store.notes.insert(Note(title: "New Note", text: ""), at: 0)
                    } label: {
                        Label("New Note", systemImage: "square.and.pencil")
                    }
                }
                ToolbarItem {
                    ShareLink(item: store.notes.map(\.title).joined(separator: "\n")) {
                        Image(systemName: "square.and.arrow.up")
                    }
                }
                ToolbarItem {
                    Menu {
                        Picker("Sort By", selection: $sortOrder) {
                            ForEach(SortOrder.allCases, id: \.self) { order in
                                Text(order.rawValue)
                            }
                        }
                    } label: {
                        Image(systemName: "ellipsis")
                    }
                }
                #if os(macOS)
                ToolbarItem {
                    Button { openSettings() } label: { Label("Settings", systemImage: "gearshape") }
                }
                #endif
            }
            .alert("Are you sure?", isPresented: Binding(get: { noteAwaitingDelete != nil }, set: { if !$0 { noteAwaitingDelete = nil } })) {
                Button("Delete", role: .destructive) {
                    if let note = noteAwaitingDelete {
                        store.delete(note, undoManager: undoManager)
                    }
                }
                Button("Cancel", role: .cancel) {}
            }
            .sheet(item: $editedNote) { note in
                NoteEditor(note: store.binding(for: note))
            }
        }
    }
}

struct NoteEditor: View {
    @Binding var note: Note
    @Environment(\.dismiss) private var dismiss

    var body: some View {
        NavigationStack {
            ArrangementView {
                TextEditor(text: $note.text)
            } secondary: {
                NoteOutline(text: note.text)
            }
            .navigationTitle($note.title)
            .toolbar {
                ToolbarItem(placement: .cancellationAction) {
                    Button("Cancel") { dismiss() }
                }
                ToolbarItem(placement: .confirmationAction) {
                    Button("Done") { dismiss() }
                }
            }
        }
    }
}

struct NoteOutline: View {
    let text: String

    var body: some View {
        List(text.split(separator: "\n").filter { $0.hasPrefix("#") }, id: \.self) { heading in
            Text(heading).font(.callout)
        }
    }
}

struct TrashList: View {
    @Bindable var store: NoteStore
    @State private var isConfirmingEmpty = false

    var body: some View {
        NavigationStack {
            List(store.trash) { note in
                Text(note.title).font(.body)
            }
            .navigationTitle("Trash")
            .toolbar {
                ToolbarItem {
                    Button("Empty Trash", systemImage: "trash.slash") { isConfirmingEmpty = true }
                        .disabled(store.trash.isEmpty)
                        .confirmationDialog(
                            "Permanently delete ^[\(store.trash.count) note](inflect: true)?",
                            isPresented: $isConfirmingEmpty,
                            titleVisibility: .visible
                        ) {
                            Button("Delete ^[\(store.trash.count) Note](inflect: true)", role: .destructive) { store.emptyTrash() }
                            Button("Cancel", role: .cancel) {}
                        } message: {
                            Text("This can't be undone.")
                        }
                }
            }
        }
    }
}

struct SearchView: View {
    @Bindable var store: NoteStore
    @State private var query = ""

    var body: some View {
        NavigationStack {
            List(store.notes.filter { query.isEmpty || $0.title.localizedCaseInsensitiveContains(query) }) { note in
                Text(note.title).font(.body)
            }
            .navigationTitle("Search")
            .searchable(text: $query, prompt: "Search notes")
        }
    }
}
