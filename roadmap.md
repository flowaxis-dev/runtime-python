# Roadmap

- In review â€” Python ZIP adapter preview.
- Qualify pinned Python runtimes, dependency locks and a Core contract before routing consumers.
- Verify compatibility with Core and obtain publication approval before making a major ref available.

Core candidate · Use separate build and test jobs with Python 3.12. The default runs both. Build writes a fixed-metadata, stored ZIP with handler.py only. Require passing tests and compare bytes independently before any reuse. Dependencies remain unsupported.
