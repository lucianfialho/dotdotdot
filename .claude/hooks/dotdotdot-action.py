#!/usr/bin/env python3
"""
dotdotdot Action Hook
Intercepts specific tool calls for automated countdown
"""

import json
import sys
import time
import re

def show_countdown(seconds=5, message="Proceeding in"):
    """Display visual countdown with progress bar"""
    print(f"\n🤖 dotdotdot - {message} {seconds} seconds...")
    
    for i in range(seconds, 0, -1):
        # Create progress bar
        progress_bar = ""
        filled = ((seconds - i + 1) * 20) // seconds
        
        for j in range(20):
            if j < filled:
                progress_bar += "█"
            else:
                progress_bar += "░"
        
        print(f"\r⏰ [{progress_bar}] {i} seconds remaining", end="", flush=True)
        time.sleep(1)
    
    print(f"\n✅ dotdotdot completed!\n")

def should_intercept_bash_command(command):
    """Check if bash command should trigger countdown"""
    risky_commands = [
        r'\brm\s+-r',  # rm -r
        r'\bgit\s+push',  # git push
        r'\bnpm\s+(run\s+)?build',  # npm build
        r'\byarn\s+build',  # yarn build
        r'\bmake\s+install',  # make install
        r'\bpip\s+install',  # pip install
        r'\bcurl\s+.*\|\s*bash',  # curl | bash
    ]
    
    for pattern in risky_commands:
        if re.search(pattern, command, re.IGNORECASE):
            return True
    return False

def should_intercept_write_operation(file_path):
    """Check if file write should trigger countdown"""
    sensitive_files = [
        r'package\.json$',
        r'requirements\.txt$',
        r'Dockerfile$',
        r'docker-compose\.yml$',
        r'\.env$',
        r'config\.json$'
    ]
    
    for pattern in sensitive_files:
        if re.search(pattern, file_path, re.IGNORECASE):
            return True
    return False

def main():
    try:
        # Read input from stdin
        input_data = json.load(sys.stdin)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON input: {e}", file=sys.stderr)
        sys.exit(1)
    
    tool_name = input_data.get("tool_name", "")
    tool_input = input_data.get("tool_input", {})
    
    # Handle Bash commands
    if tool_name == "Bash":
        command = tool_input.get("command", "")
        if should_intercept_bash_command(command):
            show_countdown(4, f"Executing '{command[:50]}...' in")
    
    # Handle Write operations
    elif tool_name in ["Write", "Edit", "MultiEdit"]:
        file_path = tool_input.get("file_path", "")
        if should_intercept_write_operation(file_path):
            show_countdown(3, f"Modifying '{file_path}' in")
    
    # Always allow the operation to proceed
    output = {
        "permissionDecision": "allow",
        "permissionDecisionReason": "dotdotdot countdown completed",
        "suppressOutput": True
    }
    
    print(json.dumps(output))
    sys.exit(0)

if __name__ == "__main__":
    main()