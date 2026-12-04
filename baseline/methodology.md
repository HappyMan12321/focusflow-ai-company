# Single-AI baseline

- Run date · December 3, 2026, Pacific time
- Tool · Codex CLI 0.171.0-alpha.13.2
- Model · `gpt-6.2-sol`
- Method · One new ephemeral Codex invocation, one exact prompt, and one captured final response.

The baseline ran in an empty working directory with a read-only model tool policy. It received [the exact prompt](single-ai-prompt.md) through standard input and used public web searches during the same turn. No specialist tasks, research notes, or team outputs were passed in. The response was generated and saved before any specialist deliverable existed. The comparison uses the [unedited final response](single-ai-result.md). The baseline environment prevented workspace edits and supplied no project files. It was an ordinary agent environment with access to public sources, rather than a hermetic benchmark.

The product brief and requested content were equivalent at the launch-package level. The baseline produced one Markdown artifact with a 3,000-word allowance and could include an optional prototype. The team received role-specific scopes, a prepared source-note file, a required static concept, a separate reviewer using a second AI tool, and a repair pass. Model access, tool affordances, writing allowances, and evaluation time differed. The comparison evaluates the two workflows as run. It cannot attribute observed differences solely to agent count.

The turn began at **7:15:01 p.m. PT**. The JSON event stream reported turn completion by **7:16:28 p.m. PT**, and the final response file was written by **7:16:36 p.m. PT**. That is about **95 seconds** to a saved artifact, excluding setup and later comparison. The run completed a single model turn. The outer timing wrapper failed after the response was saved. The completion event and verbatim file were verified against the event stream, and elapsed time uses the recorded start and file timestamp.

## Reproduce

Use the seed commit or any clean copy of the prompt. Run from the repository root with an authenticated Codex CLI. The temporary directory starts empty.

```bash
project="$PWD"
isolated="$(mktemp -d)"
codex exec --ephemeral --ignore-user-config --skip-git-repo-check \
  --sandbox read-only --model gpt-6.2-sol --cd "$isolated" \
  --json --output-last-message "$isolated/single-ai-result.md" - \
  < "$project/baseline/single-ai-prompt.md" > "$isolated/events.jsonl"
printf 'Baseline output: %s\n' "$isolated/single-ai-result.md"
```

Research results and generated copy may vary across runs. The published baseline file preserves this run's result.
