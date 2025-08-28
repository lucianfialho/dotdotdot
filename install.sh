#!/bin/bash

# dotdotdot Claude Code Plugin Installation Script
# Usage: curl -fsSL https://raw.githubusercontent.com/lucianfialho/dotdotdot/main/install.sh | bash

set -e

REPO_URL="https://github.com/lucianfialho/dotdotdot"

echo "🚀 Installing dotdotdot Claude Code Plugin..."

# Check if we're in a project directory
if [[ ! -d ".git" ]]; then
    echo "⚠️  Warning: Not in a git repository. Plugin will be installed globally."
    INSTALL_GLOBAL=true
else
    echo "📁 Installing plugin for current project: $(pwd)"
    INSTALL_GLOBAL=false
fi

# Create plugin directory structure
if [[ "$INSTALL_GLOBAL" == true ]]; then
    PLUGIN_DIR="$HOME/.claude"
    echo "📦 Installing globally to: $PLUGIN_DIR"
else
    PLUGIN_DIR="$(pwd)/.claude"
    echo "📦 Installing locally to: $PLUGIN_DIR"
fi

mkdir -p "$PLUGIN_DIR/hooks"

# Download plugin files
echo "📥 Downloading plugin files..."

TEMP_DIR="/tmp/dotdotdot-$$"
mkdir -p "$TEMP_DIR"

# Download hook scripts
if command -v curl &> /dev/null; then
    curl -fsSL "$REPO_URL/raw/main/.claude/hooks/dotdotdot-prompt.py" -o "$TEMP_DIR/dotdotdot-prompt.py"
    curl -fsSL "$REPO_URL/raw/main/.claude/hooks/dotdotdot-action.py" -o "$TEMP_DIR/dotdotdot-action.py"
    curl -fsSL "$REPO_URL/raw/main/.claude/settings.json" -o "$TEMP_DIR/settings.json"
elif command -v wget &> /dev/null; then
    wget -q "$REPO_URL/raw/main/.claude/hooks/dotdotdot-prompt.py" -O "$TEMP_DIR/dotdotdot-prompt.py"
    wget -q "$REPO_URL/raw/main/.claude/hooks/dotdotdot-action.py" -O "$TEMP_DIR/dotdotdot-action.py"
    wget -q "$REPO_URL/raw/main/.claude/settings.json" -O "$TEMP_DIR/settings.json"
else
    echo "❌ Neither curl nor wget found. Please install one of them."
    exit 1
fi

# Install hook scripts
echo "📋 Installing hook scripts..."
cp "$TEMP_DIR/dotdotdot-prompt.py" "$PLUGIN_DIR/hooks/"
cp "$TEMP_DIR/dotdotdot-action.py" "$PLUGIN_DIR/hooks/"
chmod +x "$PLUGIN_DIR/hooks/"*.py

# Handle settings.json
SETTINGS_FILE="$PLUGIN_DIR/settings.json"
if [[ -f "$SETTINGS_FILE" ]]; then
    echo "⚙️  Existing settings.json found. Merging hooks configuration..."
    
    # Backup existing settings
    cp "$SETTINGS_FILE" "$SETTINGS_FILE.backup.$(date +%s)"
    
    # Simple merge - add hooks if not present
    if ! grep -q '"hooks"' "$SETTINGS_FILE"; then
        # Add hooks section to existing settings
        python3 -c "
import json
import sys

# Read existing settings
with open('$SETTINGS_FILE', 'r') as f:
    settings = json.load(f)

# Read new hooks config
with open('$TEMP_DIR/settings.json', 'r') as f:
    new_config = json.load(f)

# Merge hooks
settings.update(new_config)

# Write back
with open('$SETTINGS_FILE', 'w') as f:
    json.dump(settings, f, indent=2)
"
    else
        echo "   ⚠️  Hooks section already exists. Please manually merge if needed."
        echo "   📄 Backup saved as: $SETTINGS_FILE.backup.*"
    fi
else
    echo "⚙️  Creating new settings.json..."
    cp "$TEMP_DIR/settings.json" "$SETTINGS_FILE"
fi

# Cleanup
rm -rf "$TEMP_DIR"

echo ""
echo "✅ dotdotdot plugin installed successfully!"
echo ""
echo "🎯 Plugin Features:"
echo "   • Auto-detects repetitive prompts (y, yes, ok, continue, etc.)"
echo "   • Shows countdown before risky operations (git push, rm -r, etc.)"
echo "   • Visual progress bars with colorful output"
echo "   • Seamlessly integrated with Claude Code hooks"
echo ""
echo "📋 How it works:"
echo "   1. UserPromptSubmit: Detects short confirmation prompts"
echo "   2. PreToolUse: Intercepts potentially risky commands"
echo "   3. Shows 3-5 second countdown with progress bar"
echo "   4. Automatically proceeds after countdown"
echo ""
echo "⚙️  Configuration:"
echo "   Settings: $SETTINGS_FILE"
echo "   Hook scripts: $PLUGIN_DIR/hooks/"
echo ""
echo "🔧 Customization:"
echo "   Edit the Python scripts to adjust:"
echo "   • Countdown duration"
echo "   • Pattern matching rules"
echo "   • Visual styling"
echo "   • Auto-activation triggers"
echo ""
if [[ "$INSTALL_GLOBAL" == false ]]; then
    echo "🏃 Next steps:"
    echo "   Restart Claude Code in this project to activate the plugin"
else
    echo "🌍 Global installation complete!"
    echo "   The plugin will be active in all Claude Code sessions"
fi
echo ""
echo "📖 For more info: https://github.com/lucianfialho/dotdotdot"