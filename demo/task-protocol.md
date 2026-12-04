# Task protocol

Every task Markdown file is immutable after dispatch. Under its Status heading, refer readers to the marker at `company/status/<task-stem>.json`. The coordinator dispatches by giving an agent only the path of its task and the path of its role instructions. Open prerequisite markers and outputs by path.

After writing and inspecting every required artifact, the assigned specialist runs `python3 scripts/mark-complete.py <task-stem> <output-path> [<output-path> ...]`. A marker is a receipt, not a quality verdict. Never mark missing or partial work complete. The coordinator tracks lifecycle and dispositions in `company/workflow-status.md`. Keep initial drafts immutable and put revised files under `company/revisions/`. The reviewer uses a new report for the recheck.
