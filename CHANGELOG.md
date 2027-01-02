# Changelog

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.2.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.1.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.0.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## [1.1.0] - 2026-12-27
### Added
- Cross-platform `.mcp.json` configuration using `uvx` directly (no `cmd /c` wrapper)
- New test: `test_description_mentions_cross_platform` in test_mcp_config.py

### Changed
- Fixed MCP server command from `cmd /c uvx ...` to `uvx ...` for macOS/Linux compatibility
- This resolves Issue #4: Blender MCP server does not start on macOS/Linux

### Fixed
- Removed Windows-only `cmd /c` wrapper from `.mcp.json` command field
- Configuration now works on macOS and Linux without requiring `cmd` binary
- Added cross-platform description validation test

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)
