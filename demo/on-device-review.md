# On-device OpenCode reviewer

The replay can use a local model for the reviewer. This configuration points OpenCode at IPv4 loopback and enables only the named local provider. The other roles still use Codex.

Install [llama.cpp](https://github.com/ggml-org/llama.cpp/releases/tag/b12973) and download the [Qwen3.5 4B Q4_K_M GGUF](https://huggingface.co/ggml-org/Qwen3.5-4B-GGUF/blob/main/Qwen3.5-4B-Q4_K_M.gguf). The verified SHA-256 is `217002fa8008ef4fc6d548353a3aebef055a96e6ff8e0e2c0953ef8254a89c14`. Keep the model outside the repository. Run:

```bash
llama-server --model /path/to/Qwen3.5-4B-Q4_K_M.gguf --alias qwen35-4b \
  --host 127.0.0.1 --port 39219 --no-webui --no-slots --ctx-size 32768 \
  --parallel 1 --jinja --reasoning off --temp 0.2
```

In the shell that will start the new Herdr session, set the local provider config to an absolute path in the delivered repository. The replay checkout can still use the seed tag.

```bash
export OPENCODE_CONFIG="/absolute/path/to/focusflow-ai-company/demo/opencode-local.json"
export OPENCODE_DISABLE_MODELS_FETCH=1
export FOCUSFLOW_OPENCODE_MODEL="focusflow-local/qwen35-4b"
herdr --session focusflow-replay
```

Continue the [main replay steps](../README.md#reproduce-the-herdr-workflow). If a named Herdr server already exists, start a fresh session name so its terminals inherit these values. The reviewer uses the same assignment paths and completion protocol as the hosted alternative.

## Match the recorded recheck model

The first completed review used the local provider. The recheck used the hosted DeepSeek V4.1 Flash model through OpenCode after the founder authorized use of the relevant project files. The local configuration can run both passes. To match the recorded recheck, select the hosted model in the Reviewer tab if the founder has approved using the relevant project files with that provider.

```bash
unset OPENCODE_CONFIG OPENCODE_DISABLE_MODELS_FETCH
export FOCUSFLOW_OPENCODE_MODEL=opencode/deepseek-v4.1-flash-free
```

From the workflow control terminal, run the reviewer preflight again and then dispatch the recheck.

```bash
python3 scripts/dispatch.py preflight-reviewer --wait --timeout 180
python3 scripts/dispatch.py recheck --wait
```
