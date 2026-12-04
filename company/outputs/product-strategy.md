# FocusFlow product strategy

## First pilot cohort

Start with independent client-service freelancers ages 18–45 who manage at least two active clients, already use a digital task list and calendar, report trouble with prioritization or overload, and control how they spend at least part of their workday. Screen for a recent disruption that forced them to choose which client task to do next. Use that example to verify fit and record diary frequency separately.

The [market research](market-research.md) identifies a concrete decision for this group. When a client request or slipped estimate changes the day, freelancers may have to move work across client commitments without breaking a promise. Their scheduling autonomy makes the decision testable in a personal tool. Meeting-heavy employees may need permission to defer work or use a new tool. Student demand may vary with deadline peaks, and founders may need shared team context. These are selection hypotheses. The Microsoft telemetry and survey in the research establish broader workload context. Neither measures how often this cohort replans, how much time it loses, or whether it will adopt FocusFlow.

**Assumptions to test.** Consequential disruptions recur within a workweek, freelancers can express the relevant constraints using redacted tasks, and the time saved exceeds the effort of entering and reviewing a shortlist. A missed client commitment can outweigh any time saved. Test plan validity alongside speed.

## Personas and jobs to be done

These fictional personas illustrate two situations within the same cohort.

| Persona | Trigger and current workaround | Job to be done |
| --- | --- | --- |
| Maya, independent designer with three clients | A revision arrives after lunch. She moves due dates in her task list while checking her calendar for remaining time. | When a revision lands, help me choose the next task and see which work can move without breaking a client promise. |
| Jordan, freelance web developer with two clients | A build takes longer than estimated. He keeps reprioritizing a list and carries unfinished work into the evening. | When work runs long, help me fit the remaining work into the time I have and explicitly defer what can wait so I can keep my planned stop time. |

## Positioning

**Value proposition.** Turn a short list of client tasks into one next action, a plan that fits the time you have, and explicit deferrals you approve.

**Positioning statement.** For multi-client freelancers whose day changes after a client request or slipped estimate, FocusFlow is an AI-assisted replanning tool that turns a redacted shortlist and a remaining-time budget into an editable plan. It helps freelancers see which work to do next, what can wait, and which commitments need attention.

| Alternative | How FocusFlow will compete |
| --- | --- |
| Usual task list and calendar, including Todoist | Keep existing tools as the source of truth. Test whether a recommendation with reasons and explicit deferrals speeds up the priority decision compared with manually checking time and rearranging tasks. |
| Motion | Motion already adapts schedules as availability changes. FocusFlow tests a user-approved reset with a manually entered time budget and visible trade-offs among client commitments. |
| Sunsama | Guided planning and Autoplan already support workload review and editable plans. Test whether a reset focused on a single mid-day disruption saves time with less setup. Include a matched Autoplan comparison before making comparative claims. |

Product comparisons reflect the [market research](market-research.md). Speed, input effort and repeat use are hypotheses.

## MVP and pilot experience

1. **Enter what changed.** Open a web prototype, add or update the urgent task, and enter a redacted shortlist of up to six tasks. Give each an estimated duration, a deadline if relevant and a hard-commitment flag where applicable. Enter remaining workable minutes in the next uninterrupted work block through the planned stop time, or end the block at the next fixed interruption.
2. **Review a draft.** FocusFlow proposes one next action, remaining work that fits and tasks to defer, with a short reason for each. It flags estimates the user marks as uncertain. A constraint check sums estimated durations in plan order and compares projected finish times with the block end and applicable hard deadlines. If hard commitments cannot fit, show the conflict, including any commitment already overdue, and ask the user to revise estimates, available time or constraints before confirming. Keep unresolved hard commitments visible.
3. **Confirm and reset as needed.** Let the user edit and approve the plan, then copy it into their existing tools. Reuse the shortlist within the current session when the day changes again. The user decides whether to renegotiate a commitment.

**P0, required for pilot.** Manual input, AI draft and reasons, deterministic checks, editing and approval, a copyable plan, and a manual editing path if draft generation fails. Record whether AI or manual editing was used when evaluating results. Validate edited plans before approval.

**P1, after the pilot gates.** Test optional local reuse across sessions if repeated entry drives drop-off. Defer email, calendar and task integrations, background rescheduling, automatic client messages, team features, notifications, and long-term coaching.

**Availability and data handling.** FocusFlow is a fictional product concept. Public materials can describe the proposed workflow and invite expressions of interest in an invite-only pilot if it proceeds. Use a CTA such as “Register pilot interest” only if a form is actually available. Access dates, pricing and performance remain unconfirmed.

Use synthetic examples in public demos. For a private pilot, ask participants to enter short task aliases and omit client names, contact details, files and confidential work text. The proposed prototype holds task inputs in session state. If live AI is enabled, send only the redacted shortlist and planning constraints to a configured provider and disclose its processing and retention terms before enrollment. Use synthetic data for AI demonstrations until those terms are established. With participant consent, keep pseudonymous event counts, timings and outcome codes for evaluation. Keep contact details separate from study logs, exclude task text from analytics, and clear session task state on reset or exit. Disclose the study log retention period before collecting data.

## Pilot success and decision rules

These are proposed gates for a small pilot. Report the numerator, denominator, withdrawals and missing observations separately. Count missing observations as failures for positive gates. A plan is valid when it fits the confirmed time budget and honors every confirmed hard commitment. Count unresolved conflicts as invalid plans for the speed gate even when correctly flagged.

| Measure | Denominator and threshold |
| --- | --- |
| Recurring consequential disruption | At least **5 of 8 enrolled freelancers** log a qualifying episode on at least two of five workdays. A qualifying episode forces a priority decision and delays intended work or takes at least five minutes to resolve. |
| Faster valid plan | At least **5 of the same 8 enrolled freelancers** finish a valid prototype plan in **80% or less of their usual workflow time**. A missing or invalid usual-workflow plan cannot establish a speed win. Use matched scenarios and counterbalance order and scenario assignment. Time the full process from setup and entry through approval, using the same start and end points for both methods. Validate plans against the same constraints. |
| Unprompted repeat use | At least **half of all participants enrolled in the one-workweek follow-up** independently approve a plan on two or more days with logged consequential disruptions. Report eligible days and approved-plan days alongside the participant rate. |
| Missed hard commitments | **Zero prototype-caused misses** among all hard commitments recorded in approved follow-up plans. Report the count and rate using those commitments as the denominator. Ask participants to confirm outcomes and investigate every miss and every unverified outcome before expansion. Treat zero recorded commitments as insufficient evidence. |

Start with freelancers. Advance to the unprompted follow-up only if both initial gates pass. If the recurrence gate fails, revisit the cohort choice using the research team's cross-cohort discovery plan. If the speed and validity gate fails, review entry time, overrides and constraint errors, then revise and rerun the matched test. Include willing Sunsama users in a matched Autoplan check with approved test data. If Autoplan matches on speed and validity with similar setup effort, revisit the workflow before any broader launch. Expand the invite-only pilot only if repeat use and the commitment guardrail both pass and commitment outcomes are verified. If repeat use falls short, diagnose input effort and disruption frequency. If a plan causes a missed commitment, pause expansion, correct the planning failure and retest.
