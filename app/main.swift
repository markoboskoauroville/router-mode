// Router Mode (Mantra): start (top-level code lives only in main.swift).
import AppKit

// tests/bar_colour_test.py: answers and leaves before the app starts
if CommandLine.arguments.contains("--print-bar-colour") {
    print(BarWords.drawnColour(warning: CommandLine.arguments.contains("warning"))); exit(0)
}

let app = NSApplication.shared
let delegate = AppDelegate()
app.delegate = delegate
app.setActivationPolicy(.accessory)
app.run()
