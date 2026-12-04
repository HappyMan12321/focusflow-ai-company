# 06 · Revise the product concept

## Owner

Product Builder / UX Designer

## Scope

Revise the product concept to close the review’s overdue-commitment finding and make the boundary between the public sample and a pilot-ready workflow explicit. The original prototype is the reference implementation for this documentation fix.

## Required inputs

- [Builder role instructions](../roles/builder-instructions.md)
- [Founder request](../brief/founder-request.md)
- [Task protocol](../../demo/task-protocol.md)
- [Original build assignment](04-build.md)
- [Quality review](../reviews/quality-review.md)
- [Original product concept](../outputs/product-concept.md)
- [Public prototype](../outputs/prototype/index.html)
- [Market research](../outputs/market-research.md)
- [Product strategy](../outputs/product-strategy.md)
- [Launch marketing plan](../outputs/launch-marketing-plan.md)
- [Launch content](../outputs/launch-content.md)
- [Workflow status](../workflow-status.md), including the integration items

## Prerequisite completions

Read the [build receipt](../status/04-build.json) and [review receipt](../status/05-review.json). Check their recorded hashes against the corresponding files.

## Required outputs

- [company/revisions/product-concept.md](../revisions/product-concept.md), a complete replacement concept with working relative links from the new location.
- [company/revisions/06-change-note.md](../revisions/06-change-note.md), a short record of what changed, why, how it was checked, and any remaining integration items.
- [company/status/06-revision.json](../status/06-revision.json), generated after inspecting both revision files.

## Acceptance criteria

- Clarify the “Hard commitment is overdue or absent from the plan” row in “Empty and error states.” A negative deadline is relative to now and represents overdue work. The validator identifies an overdue hard commitment and blocks approval whether it is scheduled or omitted, in both simulated and manual plans. A blank deadline still requires a hard commitment to fit within the block.
- Distinguish the public sample’s three fixed synthetic task labels, editable constraints, local rules, and manual planning from the proposed private pilot’s redacted task entry, AI drafting requirements, and readiness checks. Preserve accurate CTA, availability, and data-handling language.
- Preserve every byte of the originals and initial review. Make amendments only in the revised concept. Check that its links resolve to the existing prototype and source artifacts. Record any claims in campaign materials that still need reconciliation by the coordinator.
- Check the clarification against `evaluate` and the approval logic in the prototype. Exercise a negative deadline on a hard commitment using draft and manual paths, including omission and recovery, if a browser is available. Record the evidence and any verification limits in the change note.

## Completion condition

Inspect both files against the criteria, confirm the original build artifacts still match their receipt, and run from the repository root.

```sh
python3 scripts/mark-complete.py 06-revision company/revisions/product-concept.md company/revisions/06-change-note.md
```

## Status

See the [completion marker](../status/06-revision.json) and [workflow status](../workflow-status.md).
