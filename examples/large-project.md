# Example: Large Multi-Session Project

## Scenario

Migrating a legacy CLI tool from monolithic scripts into a modular package
with typed configs, automated tests, and updated docs across multiple
conversations.

## Example Prompt (Session 1)

> "Use apex-engineering to plan and start modularizing this CLI into `src/` modules with tests. Persist progress in `.apex/` so we can resume cleanly in a second session."

## Example Prompt (Session 2)

> "Use apex-engineering to resume the modularization from `.apex/task-state.md` and complete the remaining milestones."

## Expected APEX Workflow Trace

### Session 1
1. Runs full intake and targeted repository discovery.
2. Creates minimal `.apex/` files needed for continuity:
   - `.apex/project-context.md` (stack, confirmed test/build commands)
   - `.apex/decisions.md` (module boundary choices and rationale)
   - `.apex/task-state.md` (milestone statuses, touched files, exact next action)
3. Executes early milestones with evidence-backed verification after each.
4. Updates `.apex/task-state.md` cleanly before ending Session 1 (never stores secrets).

### Session 2
1. Reads `.apex/task-state.md` and `.apex/project-context.md` first.
2. Reconciles saved notes with **actual** `git status` and disk contents (detecting any manual edits made between sessions).
3. Resumes at the first incomplete milestone without redoing finished work.
4. Completes implementation, runs full verification matrix, reviews full diff, syncs docs.
5. Updates `.apex/task-state.md` to `completed` and produces the final report using the completion report template.
