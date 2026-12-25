// @file: RootView.swift
// @desc: root tabs for Tripnote app
import SwiftUI
import UIKit

struct RootView: View {
    @AppStorage("darkMode") private var darkMode = false
    @State private var selection = 0
    @State private var showCompose = false
    @State private var showDelete = false
    @State private var showSettings = false

    var isPad: Bool { UIDevice.current.userInterfaceIdiom == .pad }
    var screenWidth: CGFloat { UIScreen.main.bounds.width }

    var body: some View {
        TabView(selection: $selection) {
            TripsList(showDelete: $showDelete)
                .tabItem { Image(systemName: "airplane") }
                .tag(0)
            Color.clear
                .tabItem { Label("New Trip", systemImage: "plus.circle.fill") }
                .tag(1)
            MapScreen()
                .tabItem { Image(systemName: "map") }
                .tag(2)
            if isPad {
                StatsScreen()
                    .tabItem { Label("Statistics And Insights", systemImage: "chart.bar") }
                    .tag(3)
            }
        }
        .onChange(of: selection) { _, new in
            if new == 1 { showCompose = true; selection = 0 }
        }
        .preferredColorScheme(darkMode ? .dark : .light)
        .sheet(isPresented: $showCompose) {
            NavigationStack {
                ComposeTrip()
                    .toolbar {
                        ToolbarItem(placement: .topBarTrailing) {
                            Button("Done") { showCompose = false }
                        }
                    }
                    .sheet(isPresented: $showSettings) { SettingsScreen(darkMode: $darkMode) }
            }
            .interactiveDismissDisabled()
        }
        .alert("Error", isPresented: $showDelete) {
            Button("Yes", role: .destructive) { }
            Button("No") { }
        } message: {
            Text("Are you sure?")
        }
    }
}

struct TripsList: View {
    @Binding var showDelete: Bool
    let trips = ["Lisbon", "Kyoto", "Oaxaca"]

    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(spacing: 8) {
                    ForEach(trips, id: \.self) { trip in
                        HStack {
                            Text(trip)
                                .font(.system(size: 15, weight: .light))
                                .foregroundColor(Color(red: 0.2, green: 0.2, blue: 0.2))
                            Spacer()
                            Text("3 days")
                                .font(.system(size: 9))
                                .foregroundColor(.gray)
                            Image(systemName: "trash")
                                .frame(width: 20, height: 20)
                                .onTapGesture { showDelete = true }
                        }
                        .padding(10)
                        .frame(width: UIScreen.main.bounds.width - 32)
                        .glassEffect()
                    }
                }
            }
            .navigationTitle("Tripnote")
            .toolbarBackground(Color.indigo, for: .navigationBar)
            .toolbarBackground(.visible, for: .navigationBar)
            .toolbar {
                ToolbarItem(placement: .topBarLeading) {
                    Button("Back") { }
                }
                ToolbarItemGroup(placement: .topBarTrailing) {
                    Button { } label: { Image(systemName: "line.3.horizontal.decrease") }.tint(.orange)
                    Button { } label: { Image(systemName: "square.and.arrow.up") }.tint(.green)
                    Button { } label: { Image(systemName: "gearshape") }.tint(.pink)
                    Button { } label: { Image(systemName: "ellipsis") }.tint(.red)
                }
            }
        }
    }
}

struct SettingsScreen: View {
    @Binding var darkMode: Bool
    var body: some View {
        Form {
            Toggle("Dark Mode", isOn: $darkMode)
            Toggle("", isOn: .constant(true))
            Text("Tap here to click the button and rate us!")
        }
        .onAppear { requestReview(); requestPushPermission(); requestLocation() }
    }
}

struct ComposeTrip: View { var body: some View { Text("Compose") } }
struct MapScreen: View { var body: some View { Text("Map") } }
struct StatsScreen: View { var body: some View { Text("Stats") } }
func requestReview() {}
func requestPushPermission() {}
func requestLocation() {}
