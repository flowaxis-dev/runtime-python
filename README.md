# Python ZIP adapter preview

Run the flat, dependency-free Python handler fixture on a disposable runner. The packager requires tests, packages only handler.py, verifies the archive contents and returns SHA-256. Configure handler.handle in a future consumer. Test code runs locally and must never receive credentials. No dependency installation, native extension packaging or Core route is included.

```sh
python -m unittest discover -s tests -v
```

Two package tests exercise a valid handler, missing input and zero-test rejection. See [progress](docs/progress.md) and [roadmap](roadmap.md).
