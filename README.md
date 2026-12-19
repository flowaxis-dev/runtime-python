# Python ZIP adapter preview

Run the flat, dependency-free Python handler fixture on a disposable runner. The packager requires tests, packages only handler.py, verifies the archive contents and returns SHA-256. Configure handler.handle in a future consumer. Test code runs locally and must never receive credentials. No dependency installation, native extension packaging is included.

```sh
python -m unittest discover -s tests -v
```

Package tests exercise a valid handler, missing input and zero-test rejection. See [progress](docs/progress.md) and [roadmap](roadmap.md).

Core candidate - Use separate build and test jobs with Python 3.12. The default runs both. Build writes a fixed-metadata, stored ZIP with handler.py only. Require passing tests and compare bytes independently before any reuse. Dependencies remain unsupported.
