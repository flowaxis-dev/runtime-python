# Engineering checkpoint

## 2026-12-19

Initial preview on feature/offline-adapter for release/0.1.0. Two package tests exercise a valid handler, missing input and zero-test rejection. See the [PR and checks](https://github.com/flowaxis-dev/runtime-python/pulls?q=is%3Apr+head%3Afeature%2Foffline-adapter) for the reviewed revision. Qualify pinned Python runtimes, dependency locks and a Core contract before routing consumers. No live operations.

Core candidate - Use separate build and test jobs with Python 3.12. The default runs both. Build writes a fixed-metadata, stored ZIP with handler.py only. Require passing tests and compare bytes independently before any reuse. Dependencies remain unsupported.

External consumer pilot pins Core d0b7aeb57c82f740510f7269b5f149285ee2e15f for push and PR. Compare both candidate hashes against a fresh package from the exact Git blob. No deployment or artifact upload.

Core 2af7fd5fd42ef85bd8a59a4e9867cce66e786b18 pilot on push and PR. Compare the fixed-metadata Python ZIP with independent local bytes. The reviewer signs outside CI. No deployment or upload.

Requalify push and PR at Core 2e902953d1596829cfc740afa7e42e0c2534695a. The updated compatibility matrix includes simulated Python delivery. Evidence from earlier pilots cannot authorize reuse.

## 2026-12-26 · Core pin

The Core reusable workflows in this repository are pinned to the commit of v2.1.0, `f1f4c97c6bd4cab9e2c6f4884ad33e305330a731`. Verified by the pull request checks only. No cloud qualification.

## 2026-12-26 · Release flow

`release-flow.yml` calls the flow of Core `v2.1.0`: it opens the pull requests from a change to `release/X.Y.Z` and from there to `main`, and the merge into `main` creates the tag. People only merge. The first tag of the flow in this repository is `v1.0.1`. No library code changed.

## 2026-12-29 · GitHub App in the release flow

`release-flow.yml` and the review check use Core `v3.0.0`. The pull requests of the flow are opened with a token of the GitHub App in `FLOW_APP_CLIENT_ID` and `FLOW_APP_PRIVATE_KEY` instead of `FLOW_TOKEN`, so their checks start without a click. Without the App the run fails and says what is missing. The tag still uses `GITHUB_TOKEN`.
