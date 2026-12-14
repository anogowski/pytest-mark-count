# Changelog

## [1.0.2] - 2026-12-14

### Added
- Published an API reference for the plugin and its count keys.

### Changed
- Expanded NumPy-style docstrings for the plugin and test examples.

## [1.0.1] - 2026-12-14

### Fixed
- Install the plugin in tox environments so release validation works in clean checkouts.

## [1.0.0] - 2026-12-13

### Changed
- Modernized the plugin for pytest 9 public APIs and supported pytest 9.0.2 or later.
- Updated supported Python versions to Python 3.10 through 3.15.
- Migrated development dependencies and lock handling to uv, Ruff, ty, and tox-uv.

### Fixed
- Restored marker counting and collection reporting with pytest 9.0.2 and pytest 9.2.0.
- Added reliable parsing for the `--mark-count-sep` boolean option.

[1.0.2]: https://github.com/anogowski/pytest-mark-count/compare/v1.0.1...v1.0.2
[1.0.1]: https://github.com/anogowski/pytest-mark-count/compare/v1.0.0...v1.0.1
[1.0.0]: https://github.com/anogowski/pytest-mark-count/compare/v0.5.1...v1.0.0
