# Changelog

Everything that ships in WorkOS, newest first. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions follow [Semantic Versioning](https://semver.org).
Releases before 1.3.0 were written before backlog items existed, so they carry no item id. Each line since ends with its
backlog item.

## [Unreleased]

## [1.3.0] - 2026-12-15

### Added

- `TRADEMARKS.md` and `CONTRIBUTING.md`, `BACKLOG.md` and this changelog (B-001).

### Changed

- The README opens with a release badge, the brand and educational-example badges and a notice; its Contributing section
  now says the repository takes no contributions, and the phrases that invited contributions are gone from the README,
  `CLAUDE.md`, the setup guide and two commands (B-001).

## [1.2.0] - 2026-08-24

### Added

- `/ingest`, `/query-knowledge` and `/lint-knowledge` commands and their routing rows.
- An automated anonymity gate on the knowledge wiki: `scripts/privacy_check.py` scans `04-knowledge/WorkOSWiki` and
  `04-knowledge/schema`.
- A template drift test, `tests/drift/test_template_drift.py`.

### Changed

- Inbox material bound for the knowledge base goes to `04-knowledge/raw/<type>/` and is then ingested.

### Fixed

- The inbox could never be cleared: an inbox copy may now be removed once its content is filed at the destination named
  in the approved triage table.
- Bundle wikilinks broke on the first ingest: `bundle-template.md` now carries `aliases:`, and `setup/verify.py` checks
  for it.
- The 14 built `04-knowledge/` files are derived from `setup/templates/` again.

## [1.1.0] - 2026-08-23

### Added

- A `VERSION` file and a README version badge.

### Changed

- The product is named "Your Private AI Work OS" in the README, `CLAUDE.md` and the setup titles.
- The anonymity rule moved below the Session protocol as "Keeping the shareable layer reusable": it protects the
  shareable layer, not your own `01-context/` data.
- `/privacy-check` and `/audit-workos` are labelled optional pre-share checks.

## [1.0.0] - 2026-08-23

### Added

- First public release: an anonymous instruction layer kept apart from the private `01-context/`, 4 agents, 6 skills,
  7 commands, 4 workflows with approval points, a Session protocol in `CLAUDE.md`, `privacy_check.py`,
  `validate_structure.py`, a test suite, an optional Obsidian/OKF knowledge wiki scaffold and setup guides.
- Published under CC BY-SA 4.0.

[Unreleased]: https://github.com/CoachSteff/WorkOS/compare/v1.3.0...HEAD
[1.3.0]: https://github.com/CoachSteff/WorkOS/compare/v1.2.0...v1.3.0
[1.2.0]: https://github.com/CoachSteff/WorkOS/compare/v1.1.0...v1.2.0
[1.1.0]: https://github.com/CoachSteff/WorkOS/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/CoachSteff/WorkOS/releases/tag/v1.0.0
