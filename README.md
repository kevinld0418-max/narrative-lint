# narrative-lint

Deterministic static analysis and consistency verification engine for long-form serialized narratives.

## Architecture
- Streaming chapter parser -> entity/event normalization -> temporal state graph -> rule linter -> CLI/JSON report.

## Quickstart
1. pip install -e ".[dev]"
2. narrative-lint check ./sample_corpus
3. pytest

## Roadmap
- Korean particle stripping and entity alias resolution
- Temporal contradiction rules (post-mortem activity, location jumps)
- Benchmarks on 100-chapter dummy corpora
