# StudyOverlap
[Try the app](https://studyoverlap.elvenbatch10.chatgpt.site) · Ahmed Suleyman Abdi · Cosmo Hacks 2026 · College/University

Three students in Tianjin, Mogadishu and New York need an hour together. Each enters availability in their own time zone. StudyOverlap recommends a shared time, shows the local clocks and lets the group copy an invitation or download a calendar event.

## Run locally
From the extracted project directory run `python3 -m http.server 8080 -d dist` and open http://localhost:8080. Run `node test.js` for the scheduling checks. No package installation or account is needed.

## Walkthrough
Try 12 January 2027. Set Tianjin to 18:00–23:00, Mogadishu to 13:00–18:00 and New York to 08:00–12:00. A 60-minute meeting at 21:30 in China gives everyone breathing room. Move Sam's start to 09:30. Only half an hour remains, so shorten the meeting to 30 minutes and check the new 22:30 start in Tianjin.

## How to read the code
Start with dist/engine.js. Candidate instants are spaced 15 minutes apart in UTC. Intl.DateTimeFormat converts them to local dates and times using named time zones. The engine checks availability throughout the meeting, ranks by attendance, then by the smallest buffer to anyone's availability boundary, then by earlier start. An overnight window extends into the following day. Read test.js for examples. dist/chart.js draws the timeline. dist/app.js connects the controls and export actions to the results. dist/index.html supplies structure and styling.

The schedule lives in the current page. Export before refreshing. The time grid can miss off-grid starts. There is no live calendar synchronization. Confirm the local dates with participants, especially around daylight saving changes.

## AI disclosure
At Ahmed's request ChatGPT generated the implementation, interface, tests, demo and documentation. The app itself uses deterministic scheduling logic. Review and independently verify the code and describe personal contributions accurately before entering.
