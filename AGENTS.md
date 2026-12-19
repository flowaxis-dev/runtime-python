# Engineering instructions

Read roadmap.md and docs/progress.md before changes. Keep this preview optional and offline. Use only synthetic data and disposable test runners. Use development branches, PRs into release/X.Y.Z and manual promotion. Preserve review checks and do not change administration or publish without authorization. Record validation and limitations.

Core candidate - Use separate build and test jobs with Python 3.12. The default runs both. Build writes a fixed-metadata, stored ZIP with handler.py only. Require passing tests and compare bytes independently before any reuse. Dependencies remain unsupported.

Keep offline reviewer keys outside all consumer workflows.
