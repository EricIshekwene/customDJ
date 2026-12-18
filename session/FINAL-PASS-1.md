# Final pass 1: critique agents and user-story agents (after round 14)

The owner, stepping away (18 Dec, 03:39 UTC): "do all batches consecutively now and dont stop until everyhting is done if
you think you are done have critique agents go over everyhting and user agents use it following different user
stories." This pass is that. Candidate: commit `21b73ed` (round 14, linked parts) on `master`; live at
https://customdj.vercel.app once pushed (the container cannot open *.vercel.app; test locally).

## How to run the app (every agent)

- Repo `/home/user/gear-builder`, app in `app/`. Do NOT edit any tracked file. The parent owns git.
- Build your own copy so you never disturb the dev server on :5190 (not yours, never stop it):
  `cd /home/user/gear-builder/app && npx vite build --outDir /tmp/<you>/dist --emptyOutDir` then
  `npx vite preview --outDir /tmp/<you>/dist --port <your port> --strictPort` in the background; stop it by its PID at the
  end (only that PID). Ports: STORY-A 5201, STORY-B 5202, STORY-C 5203, CRIT-DESIGN 5204.
- Headless Chromium: `require('playwright')`, `chromium.launch({ args: ['--use-angle=swiftshader'] })`. Software
  rendering is slow (a few fps) and the machine is shared: give no verdict on speed, frame rate or sound. Wait for the
  canvas to settle before screenshots. Use real clicks, drags and typing like a person would, not store calls (you may
  read the store only to confirm what you saw). Desktop 1440x900 and 1024x768; phone 390x844.
- Pictures under `/tmp/<you>/`; LOOK at every picture before you describe it.
- Write your findings to `session/<YOUR-FILE>.md` (the only file you may write in the repo). Each finding: id, severity
  (blocker / should-fix / nice), what you did step by step, what you expected as that person, what happened, picture
  path. Lead the file with a five-line verdict: would this person finish, and what stopped or delighted them.
- The owner's rules to judge against: model left, all editing right on desktop (from 720 px); parts dragged from the
  right onto the model; guided, tailored editing with the camera moving to the part, no generic forms; hyper-realistic
  3D; a loaded real unit looks like the real thing ("in the style of", never affiliated); price is a labelled estimate;
  dark mode is the app's theme only (nothing on the device glows except the jog's "Glow under the wheel"); search jumps
  to any setting; right-click menus fit the thing clicked; editing one part keeps the unit coherent, earlier choices
  (the body) win, only a truly unusual move is shown as is.
- Deadline 60 minutes. Final report at most 200 words: verdict, counts by severity, the title of each blocker and
  should-fix, file path.

## The agents

STORY-A (`session/USERTEST-A-beginner.md`): a first-time DJ with no hardware knowledge builds a two-deck controller from
the Start screen to Review: picks a base, goes chapter by chapter, takes the guided tiles, adds pads by dragging, fixes
whatever the build check flags, engraves their name, switches dark mode, reads the price, copies the build code, reloads
it. Then the same on a phone.

STORY-B (`session/USERTEST-B-body-first.md`): a picky builder who chooses a small body first, then keeps asking for
bigger things: a 10 inch jog, four decks, a raised screen band, more pads, a tall mixer section. Expects the unit to stay
sensible and the body to stay as chosen unless they tap "Body grows". Then switches to Advanced mode, drags the band
between stops, forces a part off its spot, uses "Keep it my way", checks the amber outline and Review list, "Put it back
in line", and Undo after each.

STORY-C (`session/USERTEST-C-real-unit.md`): a working DJ who starts from their favourite real unit (try the Rane
Performer style, a CDJ-3000 style player and a Xone:92 style mixer), checks it looks like the real one, then makes it
theirs: swaps the jog for another device's, changes finish and colours, adds a part, uses search and right-click, checks
price and the build check, and compares against what they know of the real unit.

CRIT-DESIGN (`session/CRITIQUE-1-design.md`): a senior product designer (Apple first, then Nike By You and Resend as the
bar) walks every step and chapter at 1440, 1024 and 390 wide in light and dark, and critiques hierarchy, copy, spacing,
consistency, motion, empty and error states, and every place that feels like a generic form. Compare with
`session/DESIGN-REFS.md`.

CRIT-CODE (`session/CRITIQUE-1-code.md`): a staff engineer reads the whole of `app/src` (not just round 14) for
correctness bugs, state that can go stale or loop, places where the rules, price and 3D disagree about the same build,
sanitize and build-code holes, dead code and duplicated logic, performance traps on every frame, and tests that assert
too little. No browser needed; run tests if useful. Report file:line for each finding.
