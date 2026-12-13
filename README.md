# UNO Q Hackout Submissions

Submit your Arduino UNO Q app by opening a pull request that adds or replaces **one ZIP file**. Put your team and project details in the `app.yaml` inside the ZIP.

## Find your submission folder

On event day, the organizers will share the **event directory name**. Replace `<event-directory>` with that exact name wherever it appears below. Choose the folder for your track.

| Track | Submission path |
| --- | --- |
| Arcade | `<event-directory>/arcade-track/<github-username>.zip` |
| Robocar | `<event-directory>/robocar-track/<github-username>.zip` |

For example, if the organizers announce `demo-day` and your GitHub username is `Alice-Git`, submit an Arcade entry at `demo-day/arcade-track/alice-git.zip`. Use the directory announced for your event, even if you see folders from earlier events.

- Use the submitting attendee’s GitHub username in lowercase. For a team, choose one member to submit on everyone’s behalf.
- Submit once per track per event with that username. Keep the same filename and path for corrections.

## Prepare your app

Before exporting, update `name` and `description` in your app's `app.yaml`. Include the following information in `description` so reviewers can identify your team and run your app from the ZIP alone.

```yaml
name: Pixel Rally
description: |
  Event: demo-day
  Track: arcade-track
  Members: Alice Example (@alice-git), Bob Example (@bob-example)
  Summary: A maze racing game controlled with the Modulino joystick.
  Run: Import into Arduino App Lab, select the UNO Q, and run the app.
  Controls: Joystick steers. Button A starts or restarts a round.
  Setup and calibration: Describe required hardware settings, dependencies,
    calibration values, and any extra steps needed to reproduce your demo.
  Known limitations: List incomplete features or issues, or write "None".
  Credits: List reused code, assets, models, and their sources, or write "None".
```

Use the announced directory name for `Event` and your folder name (`arcade-track` or `robocar-track`) for `Track`. Replace the rest of the example with your own details. List every team member and their GitHub handle. Keep the `description: |` indentation shown above.

Edit only `name` and `description`. **Preserve your existing `ports`, `bricks`, `icon`, and any other app configuration**. Do not add separate top-level metadata fields for the submission.

Export your completed app from App Lab and rename the exported archive to `<github-username>.zip`. The ZIP must contain `app.yaml` at its root, together with the code, dependency declarations, assets, and calibration files your app needs. Do not wrap the app in another folder inside the ZIP. The starter apps use this layout.

```text
<github-username>.zip
├── app.yaml
├── python/
└── sketch/
```

Check that the final ZIP imports and runs on your UNO Q. Remove credentials, tokens, and other secrets before exporting.

## Open your submission pull request

1. Fork this repository and clone your fork. If you forked before the event, sync your fork with `main` first. Create a branch for your submission.
2. Place your `<github-username>.zip` directly in your track folder under the announced event directory. If the folder is missing, check the spelling and ask an organizer before creating anything.
3. Commit and push the ZIP to your fork. Open a pull request against [aaishikasb/uno-q-hackout-submissions](https://github.com/aaishikasb/uno-q-hackout-submissions) on `main`.
4. Use a clear title such as `Arcade Submission: Pixel Rally - @alice-git` or `Robocar Submission - @bob-example`.
5. Open **Files changed** and confirm that only your ZIP appears. Leave the README, folder markers, and other participants’ files untouched.

The ZIP and its bundled `app.yaml` are your submission. A PR description, issue, external link, or loose `app.yaml` cannot replace them.

### Checks and corrections

The **Submission format** check looks for one ZIP named after the pull request author in an open event and track folder. It checks for a single `app.yaml` at the ZIP root. It does not run your code. Organizers review the details and demo separately.

If GitHub shows **Awaiting approval**, an organizer may need to approve the check. If the check flags a problem, correct the file or path and push to the same branch. The pull request updates automatically. If your submission has already merged, open a new pull request replacing only the ZIP at the original path. Ask an organizer if the track has closed.

## Past events

- [Northeastern Silicon Valley Hackathon](10-24-neu/) · [Arcade](10-24-neu/arcade-track/) · [Robocar](10-24-neu/robocar-track/)

## For organizers

Before announcing the directory name, create `<event-directory>/arcade-track/.open` and `<event-directory>/robocar-track/.open` on `main`. Each empty `.open` file keeps its folder in Git and opens that track for submissions. Share only the directory name. No README or workflow edits are needed.

To close a track, remove only its `.open` file. Leave submitted ZIPs in place. The check is advisory. Before merging, confirm the event is still open and review the team details and app.

## Licensing and Intellectual Property

Participants retain ownership of their original submissions.

By submitting a project, participants grant the challenge
organizers a non-exclusive, royalty-free license to host,
run, evaluate, demonstrate, and showcase their submissions
for challenge-related purposes, with appropriate attribution.

Unless explicitly licensed by the respective authors, submissions
are not made available for unrestricted reuse, modification,
or redistribution.
