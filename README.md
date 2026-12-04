# FocusFlow launch studio

FocusFlow is a fictional AI productivity product for adults ages 18–45 who already use digital task tools and struggle to decide what to do next. The project runs a one-person launch company. The founder works through one coordinator, and five specialists use separate Herdr terminals to build, review, and revise the launch package.

**Start with the [final launch package](company/final/launch-package.md), [workflow evidence](demo/workflow-notes.md), or [single-AI comparison](comparison/multi-agent-vs-single-ai.md).**

## Company and agent roles

| Role | AI tool | Responsibility |
| --- | --- | --- |
| [Coordinator / product manager](company/coordinator-instructions.md) | Codex | Receives the [founder request](company/brief/founder-request.md), assigns work, reads drafts, commissions review and revisions, and integrates the approved package. |
| [Market researcher](company/roles/researcher-instructions.md) | Codex | Evaluates user needs, alternatives, opportunities and risks. |
| [Product strategist](company/roles/strategist-instructions.md) | Codex | Chooses a first cohort, writes positioning and sets product scope and pilot goals. |
| [Growth marketer](company/roles/marketer-instructions.md) | Codex | Plans acquisition and measurement and writes campaign copy. |
| [Product builder](company/roles/builder-instructions.md) | Codex | Designs the user journey, interface and static concept. |
| [Independent reviewer](company/roles/reviewer-instructions.md) | OpenCode | Checks the drafts, assigns severity to specific issues and verifies the revision. |

The specialist roles had one shared Git checkout and one Herdr terminal each. The coordinator authored the [task files](company/tasks/). Dispatch passed the task path to each agent. The agents opened their role file and dependencies, saved deliverables directly, and published [completion receipts](company/status/) that record the terminal, tool, timestamp and artifact hashes. The [workflow status](company/workflow-status.md) records the lifecycle, while review reports carry the quality verdict. See the [task protocol](demo/task-protocol.md).

## Deliverables

| Deliverable | Repository path |
| --- | --- |
| Research and competitor comparison | [Market research](company/outputs/market-research.md) |
| Target customer and positioning | [Product strategy](company/outputs/product-strategy.md) |
| Launch strategy, campaign and sample posts and email | [Approved campaign and content, linked from the launch package](company/final/launch-package.md) |
| Product and landing-page concept | [Revised concept specification](company/revisions/product-concept.md) · [Static prototype](company/outputs/prototype/index.html) |
| Quality review and verification | [Initial review](company/reviews/quality-review.md) · [Revision verdict](company/reviews/revision-verdict.md) |
| Preserved originals, revision assignment, and revised deliverables | [Initial outputs](company/outputs/) · [Revision task](company/tasks/06-revision.md) · [Revised files](company/revisions/) · [Change note](company/revisions/06-change-note.md) |
| Revised final package | [Founder handoff](company/final/launch-package.md) |
| Baseline and comparison | [Exact prompt](baseline/single-ai-prompt.md) · [Baseline response](baseline/single-ai-result.md) · [Methodology](baseline/methodology.md) · [Comparison](comparison/multi-agent-vs-single-ai.md) |
| Herdr demonstration | [Workflow notes and run evidence](demo/workflow-notes.md) |

Open the prototype locally in a browser to try the simulation. [Desktop preview](demo/prototype-preview.png) · [Browser verification](demo/prototype-verification.md)

## Reproduce the Herdr workflow

1. Install [Herdr](https://herdr.dev/tui/docs/install/), a signed-in [Codex CLI](https://learn.chatgpt.com/docs/codex/cli), [OpenCode](https://github.com/anomalyco/opencode), and Python 3.9 or later with Bash and Git on macOS or Linux. The recorded run used Herdr **0.9.5**, Codex **0.171.0-alpha.13.2** with `gpt-6.2-sol`, and OpenCode **1.19.6**. For the recorded OpenCode major version, the npm package is `opencode-ai@1.19.6`. Set up the [on-device reviewer](demo/on-device-review.md) before starting Herdr. Its configuration selects `focusflow-local/qwen35-4b` and restricts model calls to a local endpoint.
2. Create a clean checkout of the seed. The seed contains the inputs and workflow scripts. Restore the current workflow tooling and integration checkpoint. The checkout starts without generated briefs, drafts or receipts.

   ```bash
   git worktree add --detach ../focusflow-replay workflow-seed
   cd ../focusflow-replay
   git restore --source=main -- opencode.json scripts company/checkpoints/04-integrate.md
   ```

3. Start `herdr --session focusflow-replay` with the environment settings in the [on-device reviewer setup](demo/on-device-review.md). In another terminal at the replay repository root, create the shared workspace and record its terminal IDs.

   ```bash
   python3 scripts/herdr-layout.py --session focusflow-replay
   python3 scripts/dispatch.py preflight-reviewer --wait --timeout 180
   python3 scripts/dispatch.py plan --wait
   ```

4. Dispatch the stages in order. Each command waits for its result. Resolve a failure before starting the next command. The coordinator publishes task 05 at the review checkpoint and tasks 06–07 at the revision checkpoint.

   ```bash
   python3 scripts/dispatch.py research --wait
   python3 scripts/dispatch.py strategy --wait
   python3 scripts/dispatch.py marketing --wait
   python3 scripts/dispatch.py build --wait
   python3 scripts/dispatch.py commission-review --wait
   python3 scripts/dispatch.py review --wait
   python3 scripts/dispatch.py commission-revision --wait
   ```

5. Read the review and task 06. Use the role named there for the revision, then request independent recheck and integration. The recorded run assigned the revision to the Builder.

   ```bash
   python3 scripts/dispatch.py revise --role builder --wait
   python3 scripts/dispatch.py recheck --wait
   python3 scripts/dispatch.py integrate --wait
   ```

### Inspect or resume a stage

The reviewer preflight runs the configured OpenCode model in the reviewer terminal against a disposable, synthetic assignment. It verifies that the model can read the fixture, write a report, and publish a matching receipt. Run it again after changing the reviewer model or its permissions.

Each dispatch records an attempt under `.run/stages/` with its terminal, status, deadline and logs. The default deadline is 600 seconds from when the pane starts the stage. Use `--timeout` to set a different stage deadline. With `--wait`, the dispatcher exits unsuccessfully if a stage times out, the agent exits unsuccessfully, or the expected output or receipt is missing. The pane runner terminates a timed-out agent's process group.

```bash
python3 scripts/dispatch.py review --status
python3 scripts/dispatch.py review --retry --wait
python3 scripts/verify-receipts.py
```

Inspect the status and its log, fix the cause, and retry the incomplete stage from an idle pane. Supply the original `--role` when retrying `revise`. Each retry keeps previous attempt records and logs. Inspect any partial artifacts before retrying. Published receipts protect completed assignments from reruns. If the agent published its receipt and then exited unsuccessfully, verify the receipt and inspect the recorded exit before continuing. [Herdr CLI reference](https://herdr.dev/tui/docs/cli-reference/)

## Baseline, findings, and limitations

The isolated baseline used one Codex invocation and one prompt. It had public web search and no team artifacts were supplied. The team used the same scenario, role-specific prompts, a prototype requirement, and an independent quality pass. [Baseline methodology](baseline/methodology.md)

The [comparison](comparison/multi-agent-vs-single-ai.md) shows that the team delivered a tested simulation, clearer pilot gates and a verifiable revision. The baseline produced stronger early monetization ideas and arrived in about 95 seconds. The team took 34 minutes and 42 seconds including review recovery. This was one unblinded run per approach, with different inputs, model/tool composition and deliverable requirements. The fictional product has no pilot outcomes, conversion data, or measured productivity effects.
