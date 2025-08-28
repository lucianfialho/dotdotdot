# dotdotdot

**Automatic countdown and skip functionality** - *reticências = skipping part of the story*

A Claude Code plugin that automatically detects repetitive interactions and provides visual countdowns with progress bars. Perfect for automating confirmations and adding deliberate pauses before potentially risky operations.

## Installation

### One-Line Installation (Recommended)

```bash
curl -fsSL https://raw.githubusercontent.com/lucianfialho/dotdotdot/main/install.sh | bash
```

This will:
- Auto-detect if you're in a project (local install) or install globally
- Download and configure all plugin files
- Merge with existing Claude Code settings
- Set up hooks for automatic activation

### Manual Installation

1. **Create plugin directory:**
```bash
# For current project
mkdir -p .claude/hooks

# For global installation
mkdir -p ~/.claude/hooks
```

2. **Download hook scripts:**
```bash
# Download to project directory
curl -fsSL https://raw.githubusercontent.com/lucianfialho/dotdotdot/main/.claude/hooks/dotdotdot-prompt.py -o .claude/hooks/dotdotdot-prompt.py
curl -fsSL https://raw.githubusercontent.com/lucianfialho/dotdotdot/main/.claude/hooks/dotdotdot-action.py -o .claude/hooks/dotdotdot-action.py
chmod +x .claude/hooks/*.py
```

3. **Configure settings.json:**
```bash
curl -fsSL https://raw.githubusercontent.com/lucianfialho/dotdotdot/main/.claude/settings.json -o .claude/settings.json
```

## How It Works

The plugin uses Claude Code hooks to automatically detect and handle repetitive patterns:

### 1. UserPromptSubmit Hook
- **Trigger**: When you submit prompts like "y", "yes", "ok", "continue", "run it"
- **Action**: Shows 3-second countdown before proceeding
- **Detection**: Recognizes short confirmation patterns

### 2. PreToolUse Hook  
- **Trigger**: Before potentially risky operations
- **Action**: Shows 4-5 second countdown with operation preview
- **Examples**:
  - `rm -r` commands
  - `git push` operations  
  - `npm build` or `yarn build`
  - File modifications to `package.json`, `Dockerfile`, etc.

### Visual Features
- **Progress Bar**: 20-character animated progress bar (`█░░░░`)
- **Countdown Timer**: Shows remaining seconds
- **Colored Output**: Uses terminal colors for better visibility
- **Operation Preview**: Shows what command/action will execute

## Examples

### Automatic Prompt Detection
```bash
# These prompts will trigger auto-countdown:
> y
🤖 dotdotdot auto-activated: Detected repetitive pattern in prompt "y"
⏰ [████░░░░░░░░░░░░░░░░] 2 seconds remaining
✅ dotdotdot completed!

> continue
🤖 dotdotdot auto-activated: Detected repetitive pattern in prompt "continue"  
⏰ [████████░░░░░░░░░░░░] 1 seconds remaining
✅ dotdotdot completed!
```

### Risky Operation Interception
```bash
# Before executing risky commands:
> git push origin main
🤖 dotdotdot - Executing 'git push origin main' in 4 seconds...
⏰ [██████████░░░░░░░░░░] 2 seconds remaining
✅ dotdotdot completed!

> rm -rf node_modules
🤖 dotdotdot - Executing 'rm -rf node_modules' in 4 seconds...
⏰ [███████████████░░░░░] 1 seconds remaining  
✅ dotdotdot completed!
```

### File Modification Warnings
```bash
# Before modifying sensitive files:
> Edit package.json
🤖 dotdotdot - Modifying 'package.json' in 3 seconds...
⏰ [█████████████████░░░] 1 seconds remaining
✅ dotdotdot completed!
```

## Features

- 🎯 **Claude Code Integration**: Native hooks-based plugin
- ⏰ **Visual Countdown**: Beautiful progress bar with countdown timer
- 🤖 **Smart Detection**: Automatically recognizes repetitive patterns
- 🎨 **Colored Output**: Rich terminal colors for better UX
- ⚡ **Zero Dependencies**: Pure Python with standard library
- 🔧 **Highly Customizable**: Easy to modify patterns and timing
- 📦 **Easy Install**: One-line installation with auto-configuration
- 🛡️ **Safe Operations**: Adds deliberate pauses before risky commands

## Platform Support

- **macOS**: Full support
- **Linux**: Full support  
- **Windows**: Full support (via WSL or Git Bash)

Perfect for developers who want to add intentional friction to prevent accidents while keeping productivity high! 🚀

## Configuration

### Hook Settings

The plugin configuration is stored in `.claude/settings.json`:

```json
{
  "hooks": {
    "UserPromptSubmit": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "$CLAUDE_PROJECT_DIR/.claude/hooks/dotdotdot-prompt.py",
            "timeout": 30
          }
        ]
      }
    ],
    "PreToolUse": [
      {
        "matcher": "Bash|Write|Edit|MultiEdit",
        "hooks": [
          {
            "type": "command",
            "command": "$CLAUDE_PROJECT_DIR/.claude/hooks/dotdotdot-action.py", 
            "timeout": 30
          }
        ]
      }
    ]
  }
}
```

### Customization

#### Modify Countdown Duration
Edit the countdown seconds in the hook scripts:

**dotdotdot-prompt.py:**
```python
show_countdown(3, "Auto-detected repetitive pattern, continuing in")  # Change 3 to your preferred duration
```

**dotdotdot-action.py:**
```python  
show_countdown(4, f"Executing '{command[:50]}...' in")  # Change 4 to your preferred duration
```

#### Add Custom Patterns
**For prompt detection (dotdotdot-prompt.py):**
```python
confirmation_patterns = [
    r"^(y|yes|ok|okay|continue|proceed|go|run it|do it)$",
    r"^(execute|start|build|test|deploy)$",
    r"^(your_custom_pattern)$"  # Add your patterns here
]
```

**For risky command detection (dotdotdot-action.py):**
```python
risky_commands = [
    r'\brm\s+-r',
    r'\bgit\s+push', 
    r"^(your_custom_command_pattern)$"  # Add your patterns here
]
```

#### Modify Visual Style
Change the progress bar character or colors:
```python
# Change progress bar characters
progress_bar += "█"  # Filled
progress_bar += "░"  # Empty

# Change colors (in terminal output)
print(f"\n🤖 dotdotdot - {message} {seconds} seconds...")  # Modify emojis/text
```

### Debugging

Enable Claude Code debug mode to see hook execution:
```bash
claude --debug
```

View hook execution logs and troubleshoot any issues with pattern matching or timing.

### Disable/Enable

#### Temporarily Disable
```bash
# Rename settings file to disable
mv .claude/settings.json .claude/settings.json.disabled

# Restore to enable
mv .claude/settings.json.disabled .claude/settings.json
```

#### Selective Disable
Remove specific hook sections from `settings.json`:
- Remove `UserPromptSubmit` section to disable prompt detection
- Remove `PreToolUse` section to disable operation interception

## Philosophy

The name `dotdotdot` represents the concept of **reticências** (ellipsis) - literally "skipping part of the story." When you use `...` in writing, you're jumping over details to get to the point. This tool does the same for your command line interactions, but with intentional pauses to prevent costly mistakes.

The plugin embodies the principle of **"slow down to speed up"** - by adding brief, deliberate pauses before potentially destructive operations, it helps developers avoid time-consuming mistakes while maintaining high productivity for routine tasks.

## Troubleshooting

### Plugin Not Working
1. Verify Claude Code is running in the project directory
2. Check that `.claude/settings.json` exists and is valid JSON
3. Ensure hook scripts are executable: `chmod +x .claude/hooks/*.py`
4. Use `claude --debug` to see hook execution details

### Hooks Not Triggering
1. Check pattern matching in the hook scripts
2. Verify the `matcher` field in settings.json matches the tool names
3. Test with simple patterns first, then expand

### Installation Issues  
1. Ensure you have Python 3 installed
2. Check file permissions in the `.claude` directory
3. For global installs, verify `~/.claude` directory permissions

---

*Made with ❤️ for developers who value both speed and safety*