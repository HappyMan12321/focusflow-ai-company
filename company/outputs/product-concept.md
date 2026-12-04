# FocusFlow landing page and interactive sample

Open [the prototype](prototype/index.html) directly in a browser. The page introduces the proposed pilot workflow and lets visitors try it with three fictional tasks.

## Audience and design rationale

The first pilot would serve independent client-service freelancers ages 18–45 who manage at least two active clients, already use a digital task list and calendar, and control part of their workday. The campaign’s after-lunch revision makes the trade-off concrete. With 90 workable minutes, the 40-minute revision and 35-minute promised review leave 15 minutes, so the 30-minute draft moves to a later block. Visitors can tighten the review deadline or shorten the block to see what happens when a commitment is at risk.

The remaining-time field represents the next fixed interruption or the planned stop time, which also supports the slipped-estimate scenario. Short task aliases reduce entry effort and exposure of client details in the proposed private pilot. The preview keeps deferrals and hard commitments visible while the user makes the final decision. The approved text goes back into their existing tools. Research and strategy treat entry effort, speed, and repeat use as hypotheses for the pilot. [Market research](market-research.md) · [Product strategy](product-strategy.md)

## Flow and interface

| Area | Experience |
| --- | --- |
| Overview | The headline reads **Reset your plan when client work changes**. The supporting copy identifies FocusFlow as a fictional AI-assisted planning concept for freelancers with two or more active clients. **See the pilot concept** jumps to the walkthrough. |
| Walkthrough | Three steps explain the proposed workflow. Enter up to six aliased tasks and time remaining, review the draft and resolve conflicts, then approve and copy. The interactive sample below fixes the task aliases and lets visitors change the time budget, estimates, relative deadlines, commitment flags and uncertainty flags. |
| Draft and edits | **Generate simulated draft** runs local rules and shows the next action, subsequent tasks, projected finish minutes and deferrals. Hard commitments are placed first by deadline. Flexible tasks follow if their finish fits their deadline and the block. Choose tasks in the numbered plan slots to change order or defer flexible work. Estimates marked uncertain carry a note into the preview and export. |
| Manual planning | **Plan manually** opens empty slots with the same validation and approval controls. This models the editing path available if a future AI draft fails. |
| Approval and reuse | **Approve plan** reveals a read-only text plan. Select the text and use the browser or device copy command. Editing a slot clears approval and refreshes the preview. Editing an input clears the preview and preserves the current sample inputs for another draft or manual plan. **Reset sample** restores the original walkthrough and discards edits. |
| Availability and privacy | Explain that a pilot, if it proceeds, would be invite-only, with timing and pricing unconfirmed. Describe the synthetic sample and the private pilot’s proposed redaction and disclosure practices. |

The overview and walkthrough share one page with task cards and the three explanatory steps reflowing into a single column at narrow widths. Use native labeled controls and fieldsets, visible focus, a status announcement for edits and conflicts, and text explanations that remain readable without color. Generation moves focus to the preview heading. Approval moves focus to the copyable text.

## Empty and error states

| Condition | Response |
| --- | --- |
| Initial load or reset | Show the original sample and available actions. The result area appears after drafting or choosing manual planning. |
| Empty manual plan or zero available minutes | Show the current time budget and what remains to be scheduled. Require at least one task and a valid plan before approval. |
| Missing or invalid inputs | Use native field validation for required whole-minute values and bounds. A blank deadline means there is no stated deadline. Negative deadlines represent overdue work. |
| Duplicate task slots | Explain that each task can be chosen once and block approval until corrected. |
| A task finishes after its deadline or the block ends | Name the affected task and issue. Keep approval disabled until the visitor changes order, time, estimates or constraints, or defers a flexible task. |
| Hard commitment is overdue or absent from the plan | Identify the commitment and keep approval disabled. A missing deadline on a hard commitment still requires finishing within the block. A visitor can adjust the sample only after deciding which commitments are realistic to change. |
| JavaScript is disabled | Keep the overview and CTA available and show the expected result of the original sample in text. |

## Copy and technical assumptions

Follow the [launch copy](launch-content.md) and [campaign plan](launch-marketing-plan.md). Use **See the pilot concept** as the only landing CTA. Reserve **Register pilot interest** for a future working form with a contact-data notice. Use conditional language about the pilot and describe speed or reduced entry effort as questions for testing.

The public walkthrough is standalone HTML with inline CSS and JavaScript. It simulates a single uninterrupted work block with whole-minute estimates and no task splitting. The heuristic places hard commitments before flexible work, using the original task order for deadline ties. The validator sums durations in plan order, checks block and deadline fit, and checks that all hard commitments are included. The heuristic can miss workable arrangements, so users can edit the order and see the updated validation. The sample labels its simulation next to the controls. Task edits live in page memory, clear on reset or exit, and are never transmitted. Copying uses the device’s normal copy command.

The private pilot would need manual entry for up to six redacted tasks, live drafting if enabled, the validated manual fallback and a clear record of which planning mode was used. Before enrollment, disclose processing and retention for any AI provider and the study-log retention period. With consent, collect pseudonymous counts, timings and outcome codes, keep contact details separate, and exclude task text from analytics. The public sample collects no interest submissions or study data.
