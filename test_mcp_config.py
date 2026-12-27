#!/usr/bin/env python3
"""Test script to verify the .mcp.json configuration for cross-platform compatibility."""

import json
import sys
import os

def test_mcp_json_valid():
    """Test that .mcp.json is valid JSON."""
    mcp_path = os.path.join(os.path.dirname(__file__), '.claude', 'mcp', 'blender-skills.mcp.json')
    assert os.path.exists(mcp_path), f"MCP config not found at {mcp_path}"
    
    with open(mcp_path) as f:
        data = json.load(f)
    print(f"✓ Valid JSON loaded from {mcp_path}")
    return data

def test_command_is_uvx():
    """Test that command field is 'uvx' (not 'cmd')."""
    data = test_mcp_json_valid()
    cmd = data['mcpServers']['blender']['command']
    assert cmd == 'uvx', f"Expected command='uvx', got '{cmd}'"
    print(f"✓ command field is 'uvx' (not 'cmd /c' wrapper)")

def test_args_correct():
    """Test that args contain --python 3.11 blender-mcp."""
    data = test_mcp_json_valid()
    args = data['mcpServers']['blender']['args']
    assert args == ['--python', '3.11', 'blender-mcp'], f"Expected args ['--python', '3.11', 'blender-mcp'], got {args}"
    print(f"✓ args are correct: {args}")

def test_no_cmd_c_wrapper():
    """Test that there is no 'cmd /c' in the command."""
    data = test_mcp_json_valid()
    cmd = data['mcpServers']['blender']['command']
    # The whole point: no cmd /c wrapper
    assert cmd != 'cmd', f"FAIL: command is 'cmd' (Windows-only wrapper), should be 'uvx'"
    assert not cmd.startswith('cmd /c'), f"FAIL: command starts with 'cmd /c', should be direct 'uvx'"
    print(f"✓ No Windows-only cmd /c wrapper present")

def test_description_mentions_cross_platform():
    """Test that description field mentions cross-platform compatibility."""
    data = test_mcp_json_valid()
    desc = data['mcpServers']['blender'].get('description', '')
    assert 'cross-platform' in desc.lower(), f"Description should mention cross-platform, got: {desc}"
    print(f"✓ description mentions cross-platform: {desc}")

if __name__ == '__main__':
    print("=== MCP Config Cross-Platform Compatibility Tests ===\n")
    
    test_no_cmd_c_wrapper()
    test_command_is_uvx()
    test_args_correct()
    test_mcp_json_valid()
    test_description_mentions_cross_platform()
    
    print("\n=== All tests passed! ===")
    sys.exit(0)
