# nexus-observatory-144 — Alan Vo

Current version: `1.1.0`.

> Work in progress. This checkpoint may be incomplete or fail tests. See PLAN.md and STATUS.md before use.


94 specialist Blender skills for Cursor, Claude Code, Kiro & Codex -> MCP-powered production pipeline from blockout to engine export.

## MCP Server Configuration

The `.mcp.json` has been fixed to use `uvx` directly without the Windows-only `cmd /c` wrapper:

```json
{
  "mcpServers": {
    "blender": {
      "command": "uvx",
      "args": [
        "--python",
        "3.11",
        "blender-mcp"
      ],
      "description": "Blender MCP server - cross-platform command (uvx directly, no cmd /c wrapper)"
    }
  }
}
```

### Platform Notes

- **macOS/Linux**: Works out of the box - no `cmd` binary needed. The `uvx` command is spawned directly.
- **Windows**: If `uvx` is available as a `.cmd`/`.exe` shim and Claude Code resolves it from PATH, this config works. If not, use `"command": "cmd"` with `args: ["/c", "uvx", "--python", "3.11", "blender-mcp"]`.

### Installation

1. Ensure `uv` and `blender-mcp` are installed: `uv tool install blender-mcp`
2. The `.mcp.json` is already configured for cross-platform use.
3. Run `claude mcp list` to verify the blender server appears.

### References

- Issue: [blender-skills#4](https://github.com/arjun988/blender-skills/issues/4) - Blender MCP server does not start on macOS/Linux: `.mcp.json` uses Windows-only `cmd /c`
- Reference: [arjun988/blender-skills](https://github.com/arjun988/blender-skills)

Maintainer: Alan Vo <alanvo@gmail.com>

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)
