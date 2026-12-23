# Solo Mode pilot in space_framework

## First observation

We used the framework on a maintenance task in its own repository. The guide
index omitted the Solo PR, handoff, and installation guides. The task was to
make all three discoverable and confirm that their targets exist.
[Task record](tasks/solo-guide-discovery.json)

| Observation | Result |
| --- | --- |
| Baseline framework revision | Phase 5 at `e830466` |
| Adoption path | Local Solo profile for nsin08 on the Phase 6 branch |
| Installation | Preview plus installation took 270 ms on this Windows machine with dependencies already installed. The installer reused all four tools. The next preview reported keep for every file. |
| Task policy | Low risk for the planned guide-index edit under the committed pilot profile |
| First verification | All three new index links resolved at `b68a9f1` |
| Handoff experiment | A new single-branch clone at `cf9334b` listed the task, recovered the next action, and reported the link evidence as same-source with a clean checkout. |
| Recovery timing | Status plus resume took 430 ms, excluding cloning and human reading time. |
| Resumed action | The fresh clone ran all 19 regression tests successfully in 15.431 seconds and saved verification evidence. |
| Owner acceptance | Pending owner review of the guide index. |

The first observation demonstrates that a committed task record can carry enough
information to discover and execute the next check in a fresh checkout. The same
operator scripted both sessions. Independent human usability and comparative
productivity remain open questions. The pilot selected local adoption. GitHub
status enforcement requires separate configuration.

## Evaluation for subsequent tasks

Use the next comparable documentation fixes to establish an ordinary Git/PR
baseline and a Solo sample. Then repeat with a code change involving tests.
Record task scope and risk, start and finish times, active minutes spent on
governance, owner interventions, rework after review, and missing evidence.
At a real session break, ask the returning developer to identify the next action,
last verified revision, and blockers. Measure time until they can act, including
reading time. Record whether they needed the previous conversation.

Compare like tasks and explain differences in complexity. Continue the pilot
if handoff time falls and evidence quality improves without disproportionate
checkpointing effort. Revisit the proposed targets of 50% lower context-recovery
time and governance overhead under 10% once baseline observations exist.
