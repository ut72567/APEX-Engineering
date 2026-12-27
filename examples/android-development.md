# Example: Android Development

## Scenario

Adding an offline-friendly empty-state retry banner to a Jetpack Compose list
screen in an existing Kotlin Android app.

## Example Prompt

> "Use apex-engineering to add a retry banner when the articles list fails to load offline in our Compose app. Run the unit tests and debug build if available in this environment."

## Expected APEX Workflow Trace

1. **Task Intake**: Classifies as `feature-development` (medium scope). Defines criteria: displays banner on error state, triggers existing refresh callback, handles loading/success transitions cleanly, preserves existing UI theme.
2. **Repository Discovery**: Inspects `settings.gradle*`, `build.gradle*`, `app/src/main/`, ViewModel/UI state classes, Compose theme tokens, and existing unit tests. Checks whether Android SDK/Gradle is available and respects any workspace build constraints.
3. **Implementation Planning**: Lists edits to UI state handling (if needed), Composable component, string resources, and ViewModel/unit tests. Flags UI rendering verification as `not-verified` if no emulator/device exists.
4. **Autonomous Execution**: Implements composable reusing existing Material/theme tokens and keeps state transitions deterministic and main-thread safe.
5. **Testing & Verification**: Runs unit tests and debug APK assembly using the project's confirmed Gradle wrapper/command. Never commits `local.properties` or signing keystores.
6. **Code Review**: Checks recomposition safety, accessibility content descriptions, string localization, and diff cleanliness.
7. **Task Completion**: Distinguishes clearly between `build-verified` (debug APK compiled), `test-verified` (unit tests passed), and `not-verified` (visual check on device/emulator if unavailable).
