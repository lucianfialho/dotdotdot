#!/usr/bin/env python3
"""
dotdotdot Claude Code Plugin
Automatic countdown and skip functionality for repetitive interactions
"""

import json
import sys
import time
import subprocess
import re
from pathlib import Path

def show_countdown(seconds=5, message="Skipping in"):
    """Display visual countdown with progress bar"""
    print(f"\n🤖 dotdotdot activated - {message} {seconds} seconds...")
    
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

def detect_repetitive_pattern(prompt):
    """Detect if prompt contains repetitive patterns that could benefit from automation"""
    repetitive_patterns = [
        r"\b(yes|y|continue|proceed|ok|okay|go ahead)\b",
        r"\b(run|execute|start|build|test|deploy)\b",
        r"\b(confirm|agree|accept|approve)\b"
    ]
    
    prompt_lower = prompt.lower()
    for pattern in repetitive_patterns:
        if re.search(pattern, prompt_lower):
            return True
    return False

def should_auto_activate(prompt):
    """Determine if dotdotdot should auto-activate based on prompt content"""
    # Check for short, repetitive prompts
    if len(prompt.strip()) < 10 and detect_repetitive_pattern(prompt):
        return True
    
    # Check for common confirmation patterns
    confirmation_patterns = [
        r"^(y|yes|ok|okay|continue|proceed|go|run it|do it)$",
        r"^(execute|start|build|test|deploy)$"
    ]
    
    prompt_stripped = prompt.strip().lower()
    for pattern in confirmation_patterns:
        if re.match(pattern, prompt_stripped):
            return True
    
    return False

def main():
    try:
        # Read input from stdin
        input_data = json.load(sys.stdin)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON input: {e}", file=sys.stderr)
        sys.exit(1)
    
    prompt = input_data.get("prompt", "")
    
    # Check if we should auto-activate
    if should_auto_activate(prompt):
        # Show countdown before proceeding
        show_countdown(3, "Auto-detected repetitive pattern, continuing in")
        
        # Add context about auto-activation
        context = f"""🤖 dotdotdot auto-activated: Detected repetitive pattern in prompt "{prompt}". 
Proceeding with automated response after countdown.

Current time: {time.strftime('%Y-%m-%d %H:%M:%S')}"""
        
        # Return the context to be added to Claude's context
        print(context)
    
    # Always allow the prompt to proceed
    sys.exit(0)

if __name__ == "__main__":
    main()