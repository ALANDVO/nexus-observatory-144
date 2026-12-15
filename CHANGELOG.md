# Changelog

## 1.1.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.0.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

# CHANGELOG

## [1.0.0] - 2026-12-11
### Added
- Initial release of nexus-observatory-144
- Cross-platform `.mcp.json` configuration using `uvx` directly (no `cmd /c` wrapper)

### Changed
- Fixed MCP server command from `cmd /c uvx ...` to `uvx ...` for macOS/Linux compatibility
- This resolves Issue #4: Blender MCP server does not start on macOS/Linux

### Fixed
- Removed Windows-only `cmd /c` wrapper from `.mcp.json` command field
- Configuration now works on macOS and Linux without requiring `cmd` binary

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)
