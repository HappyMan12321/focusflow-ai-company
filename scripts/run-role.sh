#!/usr/bin/env bash
# Run one model invocation in the current Herdr terminal.
set -euo pipefail
cd "$(dirname "$0")/.."
[[ "${HERDR_ENV:-}" == 1 && -n "${HERDR_PANE_ID:-}" ]] || {
  printf '%s\n' 'Run this command in a Herdr terminal.' >&2
  exit 2
}
if [[ $# != 3 ]]; then
  printf '%s\n' 'Usage: run-role.sh codex|opencode run-label task-or-checkpoint.md' >&2
  exit 2
fi
tool=$1
label=$2
task=$3
[[ "$label" =~ ^[a-z0-9][a-z0-9-]*$ && "$task" =~ ^company/(tasks|checkpoints)/[a-z0-9-]+\.md$ && -f "$task" ]] || {
  printf '%s\n' 'Use a run label and an existing repository task or checkpoint.' >&2
  exit 2
}
mkdir -p .run company/tasks company/outputs company/reviews company/final
log=$(mktemp -d "${FOCUSFLOW_RUN_LOG_ROOT:-.run}/$label.XXXXXX")
export FOCUSFLOW_TOOL="$tool"
model=
case "$tool" in
  codex) model=${FOCUSFLOW_CODEX_MODEL:-gpt-6.2-sol} ;;
  opencode) model=${FOCUSFLOW_OPENCODE_MODEL:-focusflow-local/qwen35-4b} ;;
  *) printf 'Unknown AI tool: %s\n' "$tool" >&2; exit 2 ;;
esac
{
  printf 'pane=%s\ntool=%s\nmodel=%s\ntask=%s\n' "$HERDR_PANE_ID" "$tool" "$model" "$task"
  printf 'started_at_utc=%s\n' "$(date -u +%FT%TZ)"
} > "$log/run.txt"
printf 'FocusFlow %s · %s · %s · %s\n' "$label" "$tool" "$HERDR_PANE_ID" "$task"
prompt="Read $task from the shared repository and follow it. Read the referenced role instructions and all required input files yourself. Do only this assignment, work within the shared repository, and check the files before reporting completion. For any model task, concentrate on the requested artifact and avoid unrelated actions."
finish() {
  status=$?
  printf 'finished_at_utc=%s\nexit_status=%s\n' "$(date -u +%FT%TZ)" "$status" >> "$log/run.txt"
  printf 'FocusFlow %s finished with exit code %s. Log: %s\n' "$label" "$status" "$log"
}
trap finish EXIT
case "$tool" in
  codex)
    "${FOCUSFLOW_CODEX_BIN:-codex}" exec --ephemeral --ignore-user-config --sandbox workspace-write \
      -c 'model_reasoning_effort="low"' --model "$model" --json "$prompt" | tee "$log/events.jsonl"
    ;;
  opencode)
    set -- run --pure --model "$model" --format json --title "FocusFlow $label"
    prompt="$prompt Use your built-in read and write tools for files. The company/reviews directory already exists. Use Bash for the exact completion command in the task, without combining it with other commands. For a receipt check, run python3 scripts/verify-receipts.py if present. Use demo/prototype-verification.md for browser observations when the file exists and is relevant."
    if [[ -n "${FOCUSFLOW_OPENCODE_SESSION:-}" ]]; then
      set -- "$@" --session "$FOCUSFLOW_OPENCODE_SESSION"
      prompt="$prompt Continue using the files already read in this session. Finish writing the assigned report and publish its receipt."
    fi
    "${FOCUSFLOW_OPENCODE_BIN:-opencode}" "$@" "$prompt" | tee "$log/events.jsonl"
    ;;
esac
