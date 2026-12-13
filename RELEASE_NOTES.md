# v0.1.21 — GPT-6.3 Astra support

Set `model = "gpt-6.3-astra"` in your Codex configuration. The adapter includes the new model in its API and macOS About list and routes it to `openai/gpt-6.3-astra` through Perplexity.

For this model, none/minimal reasoning maps to low, ultra maps to max, and Pro mode is removed. Unsupported sampling and log-probability options are removed while other reasoning fields and encrypted-reasoning includes are preserved. Service tiers pass through unchanged; Perplexity supports auto/default/priority (fast is an alias) and rejects flex/ultrafast.

Existing model names and defaults, v0.1.20 older-chat subagent recovery, the 19 MB guard, automatic image recovery, and conversation reuse are retained. Audio, video, and persistent-reasoning features are outside this release's qualification.

Downloads include notarized Apple Silicon and Intel macOS apps, the Python wheel, SHA-256 checksums, and machine-readable verification. See [release verification](VERIFICATION_0.1.21_RELEASE.md).
