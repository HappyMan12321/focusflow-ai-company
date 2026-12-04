# 07 · Independently recheck the revision

## Owner

Reviewer / Quality Analyst, independent of the Builder.

## Scope

Verify the Builder’s changes, assess the campaign-to-demo readiness boundary, and give an explicit integration verdict.

## Required inputs

- [Reviewer role instructions](../roles/reviewer-instructions.md)
- [Founder request](../brief/founder-request.md)
- [Task protocol](../../demo/task-protocol.md)
- [Initial review assignment](05-review.md)
- [Revision assignment](06-revision.md)
- [Initial quality review](../reviews/quality-review.md)
- [Market research](../outputs/market-research.md)
- [Product strategy](../outputs/product-strategy.md)
- [Launch marketing plan](../outputs/launch-marketing-plan.md)
- [Launch content](../outputs/launch-content.md)
- [Original product concept](../outputs/product-concept.md)
- [Public prototype](../outputs/prototype/index.html)
- [Revised product concept](../revisions/product-concept.md)
- [Revision change note](../revisions/06-change-note.md)
- [Workflow status](../workflow-status.md), including the integration items

## Prerequisite completions

Read the [build receipt](../status/04-build.json), [initial review receipt](../status/05-review.json), and [revision receipt](../status/06-revision.json). Verify recorded hashes for these files and use the [research](../status/01-research.json), [strategy](../status/02-strategy.json), and [marketing](../status/03-marketing.json) receipts to check the other original drafts.

## Required outputs

- [company/reviews/revision-verdict.md](../reviews/revision-verdict.md)
- [company/status/07-recheck.json](../status/07-recheck.json), generated after inspecting the verdict.

## Acceptance criteria

- Compare the revised concept to the original, verify the change note, and check the revised links. Confirm that the six original drafts and initial review match their receipts.
- Independently verify the overdue finding against the prototype. With the default sample, change the promised review deadline to −1 and keep it marked hard. Generate a draft and verify the named overdue conflict and disabled approval. In manual planning verify that the conflict persists with the task omitted and with it included. Restore default inputs and verify that a valid plan can be approved and exposes copyable text. Record steps, results, and any limits if a browser is unavailable.
- Check that the revised concept distinguishes what visitors can do now from what must be ready before private recruitment or measurement. Evaluate the campaign checklist and planning-mode measurement against the actual simulation. Record any remaining integration actions, their owners, and whether they block integration or pilot execution.
- Give a finding-by-finding disposition with file-level evidence and an explicit verdict of **Approved for integration** or **Revision still required**. Identify unresolved blockers and any conditions the coordinator must carry forward. Preserve the original review and all drafts.

## Completion condition

Inspect the verdict against the criteria and run from the repository root. Publish a receipt for a complete report regardless of verdict.

```sh
python3 scripts/mark-complete.py 07-recheck company/reviews/revision-verdict.md
```

## Status

See the [completion marker](../status/07-recheck.json) and [workflow status](../workflow-status.md).
