# v0.1.21 verification

Adds `gpt-6.3-astra` through Perplexity, based on v0.1.20. Existing model defaults, older-chat subagent recovery and encrypted task-argument handling remain intact.

## Compatibility

The new model is exposed in `/v1/models` and the macOS About list. Compatibility follows the resolved upstream model for default, custom, pinned and passthrough routes. None/minimal effort maps to low; ultra maps to max; Pro mode is removed. Unsupported sampling and log-probability options are removed while other reasoning fields and encrypted-reasoning includes are preserved. Service tiers are passed unchanged; Perplexity supports auto/default/priority (fast is an alias) and rejects flex/ultrafast. This release qualifies existing Codex text, image and tool flows, without adding audio, video or persistent-reasoning functionality.

## Local checks

All **149 tests pass in each** of Python 3.10.20, 3.12.13, 3.13.14, local 3.14.6, and Intel Python 3.12.13 under Rosetta, with unchanged pinned dependencies. Coverage includes discovery/routing, reasoning normalization, Pro removal, service-tier preservation, custom and namespaced tool round trips, model changes, older-chat handoffs and encrypted assignments, continuation, image recovery, compaction, errors, cancellation, and concurrent budget reservations.

All **eight actual-client qualification runs pass**: installed CLI 0.152.0 and supported CLI 0.167.1, each exercising the new model via CLI tools, app-server tool/follow-up/compaction, oversized-image recovery, and production-guard compaction. Tests use local mocks, isolated Codex homes and ephemeral ports. Both native launcher suites pass on Apple Silicon and Intel under Rosetta, including captured About text for version 0.1.21 and the new model, window/menu-bar controls, polling, wrapping and isolated child-process lifecycle. No installed app is stopped or modified.

## Live checks and budget

GPT-6.3 Astra passes JSON and streaming completions, streamed function dispatch, returned function results, streamed conversation continuation, and a small blue PNG check through the production adapter and Perplexity. Initial none/minimal effort and unsupported sampling/log-probability parameters pass after normalization.

A dedicated persistent **$5 maximum** ledger reserves every attempt before transmission, accounting for full effective continuation history. It is separate from historical experiments; changing the report directory does not reset the allowance. Output is capped at 1,024 tokens, with no paid hosted tools. There were **7 attempts**, including an initial environment credential rejection. Accounted cost is **$0.666346**, including **4 unresolved reservations**; provider-reported cost for the remaining attempts is **$0.003370**. Unresolved amounts are retained and are not presented as confirmed charges.

Credentials are read from an owner-only temporary file without printing or storing them in evidence. Raw ledgers and provider response identifiers remain outside Git. GitHub Actions remains disabled.

## Distribution and reproduction

Final apps and the wheel are built from the merge commit. Publication requires matching frozen source and entry point, correct versions/architectures/model lists, pinned dependencies, included Pillow codecs, excluded research injection, authenticated packaged JSON/SSE model and image/limit checks, accepted notarization, stapled tickets, strict signatures and fresh-extraction Gatekeeper checks. Every published download must match SHA256SUMS.txt.

[Source and test evidence](docs/evidence/release-0.1.21.json) records completed local/live checks. [Final distribution verification](https://github.com/FredHutch/codex-perplexity-adapter/releases/download/v0.1.21/verification-v0.1.21.json) records the merge commit, package results, notarization submissions and hashes after the build.

Run `python -m unittest discover -s tests -v` in the pinned environments. Client qualification helpers accept `--model gpt-6.3-astra --output-dir ...`. Native tests run inside isolated app bundles containing current Info.plist metadata. Use `scripts/qualify_gpt63.py --key-file /path/to/owner-only-key.md` for live checks under the separate persistent cap. Historical evidence and ledgers remain unchanged. Earlier small-text readability limitations still apply.
