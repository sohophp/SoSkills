# Task-based review and acceptance

## Define a testable journey

Choose an ordinary task and a consequential mistake. Describe starting state, user knowledge, goal, acceptable outcome, safe recovery and what must never happen. Freeze the required checkpoints before collecting evidence. Cover an ordinary path, interruption or empty result, recovery and an edge condition. Keep user-supplied acceptance criteria. Separate platform guidance, design preference and contractual requirement.

Use a small record per checkpoint:

- **Cue** — before input, what tells a first-time user where to start, what changes, who is affected, cost, permanence and recovery? Compare real prominence in context to the nearest trusted product surface. A familiar label hidden below a sticky footer does not inform the decision.
- **Effort** — count taps, keys, switches of window and repeated entries along equivalent paths. Note unexplained jargon, reliance on memory, detours and feedback latency. Extra confirmation may be worth its cost. Never infer actual comprehension, abandonment or user speed without participant data.
- **Outcome** — record actual focus, command, status, changed data, next available move and recovery. Confirm failure preserves valid input and gives a correction in place. Switch to a no-op handler or fixture to exercise hazardous commands. Do not execute live destructive operations.

### Risk at the decision point

Compare the visually strongest action with initial focus, platform default, Enter from each field, explicit activation after Tab, Escape and focus after return. Record these independently. Keyboard focus can legitimately start in an input. An emphasized irreversible command paired with accidental activation or a warning visible only afterwards warrants urgent attention. Prefer a safe default or require a deliberate selection for costly mistakes. A reversible command with tested undo or an explicitly initiated final step may warrant different emphasis. Record the reason, affected scope, evidence of recoverability and residual risk. Do not infer the command from button color, focus or position.

### Collect and compare

1. Reset fixture data, viewport, DPI, zoom, locale, font settings, theme, input device and client. Give each combination a case ID. Replay the same steps on both builds. Capture stable frames after layout and transitions, then separately probe transient states. Record build outside conditions. Split comparisons when controls or journeys change meaning.
2. Collect unclipped control rectangles, clip regions, rendered text bounds and hit areas separately. Convert native or CSS coordinates to screenshot pixels using verified origin and scale. Do not scale twice. Check parent clipping as well as window bounds. A label can overflow inside an otherwise contained button.
3. For possible occlusion inspect the pixels, paint order and hit target at representative points. Exclude intentional overlays and nested controls from disjoint-pair rules. Record actual pointer or keyboard reachability as its own check. Focus ID alone cannot establish ring visibility.
4. Save observations by stable semantic ID. For design judgments document the comparison sample and observable cue. Encode a state check only when someone actually verified the criterion. Keep uncertain conclusions inferred. Remove names, identifiers, private paths, hidden image metadata and credentials before input. Reports embed full supplied images and observations. Keep both files private.
5. For [offline reports](evidence.md) include all mandatory tests even when evidence is unavailable. Use untested for context outside the declared gate. Review the report against the original requirements to catch omitted cases. Missing required coverage outside the file also prevents overall approval. Never let a successful invocation or passing subset stand for product acceptance.

## Decide

Critical means serious loss or blocked core work. Major means material harm to a required path. Minor is bounded friction with a viable workaround. Tie each to an affected user and observed consequence. Apply the same severity in both directions. Keep decorative preferences advisory unless agreed as requirements.

A confirmed critical or major current failure means **fail** even with gaps. Otherwise unresolved evidence for required checks or unmatched comparisons means **insufficient**. With only minor current failures use **conditional** and name the workaround, remediation owner if known and retest condition. **Pass** covers only verified scope. In regressions, compare pass/fail pairs per rule. Remaining failures may improve numerically without closing. A newly uncovered gap does not prove a new defect.

Lead with the decision and task impact. Give reproduction, artifact and measurement, competing explanation, proposed change, actual fix and next verification. Identify excluded environments, missing samples and the cheapest decisive follow-up. For design work document how the same role adapts across media. For optimization verify the patch in the same fixture plus at least one adjacent state.
