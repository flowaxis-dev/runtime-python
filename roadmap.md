# Roadmap

- In review — Python ZIP adapter preview.
- Exercise the Python 3.12 Feature contract on push and PR. Qualify patch pins and dependency locks before supporting packages.
- Verify compatibility with Core and obtain publication approval before making a major ref available.

Core candidate - Use separate build and test jobs with Python 3.12. The default runs both. Build writes a fixed-metadata, stored ZIP with handler.py only. Require passing tests and compare bytes independently before any reuse. Dependencies remain unsupported.

- Compare push and PR evidence using a separate reviewer and persistent replay checks before considering reuse.

- Release flow in use: pull requests and tags are created by Core `flow.yml`.
