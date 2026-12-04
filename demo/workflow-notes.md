# Herdr workflow demonstration

- **Run date** · December 3, 2026, Pacific time
- **Workspace** · FocusFlow Launch Studio, Herdr 0.9.5
- **Execution tools** · Codex CLI with `gpt-6.2-sol` and OpenCode 1.19.6 with Qwen3.5 4B on this Mac and hosted DeepSeek V4.1 Flash for the recheck. [Reviewer setup](on-device-review.md)

Herdr ran a local server. The six roles used their own terminals in separate tabs in the same workspace and operated on the same Git checkout. The controller submitted a command naming an assignment file. Each AI tool read that assignment in its own terminal and performed its work in the shared checkout. The coordinator handled assignment authoring, checkpoints and integration. Specialists alone produced their draft artifacts and completion receipts. The controller advanced through the resulting markers and activated the next terminal.

The original [founder request](../company/brief/founder-request.md) was the coordinator's starting point, through its [planning checkpoint](../company/checkpoints/01-plan.md). Research notes prepared for the team are available as a named input. Specialists received the coordinator's task path, opened the referenced role and input files themselves, and wrote results to shared paths. The reviewer received a separate assignment, with the same workspace mounted in its own Herdr terminal. The first, hosted OpenCode attempt opened draft files and stalled. Automatic approval blocked the alternate hosted model. The reviewer continued using a local model and resumed the local session after the initial file-tool configuration prevented its directory check. The hosted DeepSeek recheck began after the founder approved sharing the relevant project files with that provider. Every work handoff was a file reference.

## Terminal evidence

| Role | Tab | Terminal pane | AI tool |
| --- | --- | --- | --- |
| Coordinator | `w1:t1` | `w1:p1` | Codex |
| Researcher | `w1:t2` | `w1:p2` | Codex |
| Strategist | `w1:t3` | `w1:p3` | Codex |
| Marketer | `w1:t4` | `w1:p4` | Codex |
| Builder | `w1:t5` | `w1:p5` | Codex |
| Reviewer | `w1:t6` | `w1:p6` | OpenCode |

The [layout snapshot](herdr-layout.json) records the Herdr IDs and independent terminal IDs. The [execution record](run-record.json) ties role, pane, model, checkpoint, timestamps and receipt paths together. The [completion receipts](../company/status/) store hashes of the exact artifact bytes. Raw model events are available locally during a replay in `.run/`. The elapsed run starts at the successful planning invocation, after tool setup and one corrected launcher error. It ends at integration and excludes the subsequent comparison and GitHub publication.

## Demonstration walkthrough

1. Open the [founder request](../company/brief/founder-request.md), [coordinator instructions](../company/coordinator-instructions.md). The four first assignments are [research](../company/tasks/01-research.md), [strategy](../company/tasks/02-strategy.md), [marketing](../company/tasks/03-marketing.md) and [build](../company/tasks/04-build.md).
2. Inspect the six named tabs in Herdr or open the [layout snapshot](herdr-layout.json). Compare the [execution record](run-record.json) with the [research](../company/status/01-research.json), [strategy](../company/status/02-strategy.json), [marketing](../company/status/03-marketing.json) and [builder receipts](../company/status/04-build.json). Follow those receipts to the specialist files.
3. Open the [review task](../company/tasks/05-review.md), [review report](../company/reviews/quality-review.md), and [review receipt](../company/status/05-review.json). The reviewer saw all initial outputs after they were written.
4. Follow [the revision task](../company/tasks/06-revision.md) from issue to remedy. Compare files in [the original outputs](../company/outputs/) and [the revisions](../company/revisions/). Then check the [revised artifact receipt](../company/status/06-revision.json), [reviewer's recheck](../company/reviews/revision-verdict.md), and [recheck receipt](../company/status/07-recheck.json).
5. Open the [final launch package](../company/final/launch-package.md) and the [workflow status](../company/workflow-status.md). Load the static prototype in a browser and try the sample interaction. [Browser verification and preview](prototype-verification.md)
6. Open the [exact baseline prompt](../baseline/single-ai-prompt.md), [baseline result](../baseline/single-ai-result.md), and [comparison](../comparison/multi-agent-vs-single-ai.md). The baseline used an empty working directory and returned its one result before the first specialist artifact was created.
7. End with the [repository README](../README.md), which provides the replay instructions and links to all deliverables. A replay begins at the `workflow-seed` Git tag.
