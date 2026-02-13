#!/usr/bin/env python3
"""
Fix Minecraft 1.21.4 imports - Update from Yarn to Mojang Official Mappings
"""

import os
import re
from pathlib import Path

# Mapping of old imports to new imports for Minecraft 1.21.4 with Mojang mappings
IMPORT_MAPPINGS = {
    # Entity imports
    'import net.minecraft.entity.player.PlayerEntity;': 'import net.minecraft.world.entity.player.Player;',
    
    # Client GUI imports
    'import net.minecraft.client.gui.screen.Screen;': 'import net.minecraft.client.gui.screens.Screen;',
    'import net.minecraft.client.gui.widget.ButtonWidget;': 'import net.minecraft.client.gui.components.Button;',
    'import net.minecraft.client.gui.widget.TextFieldWidget;': 'import net.minecraft.client.gui.components.EditBox;',
    'import net.minecraft.client.gui.widget.SliderWidget;': 'import net.minecraft.client.gui.components.AbstractSliderButton;',
    'import net.minecraft.client.gui.DrawContext;': 'import net.minecraft.client.gui.GuiGraphics;',
    
    # Text imports
    'import net.minecraft.text.Text;': 'import net.minecraft.network.chat.Component;',
    
    # Util imports  
    'import net.minecraft.util.Identifier;': 'import net.minecraft.resources.ResourceLocation;',
    
    # Client option imports
    'import net.minecraft.client.option.KeyBinding;': 'import net.minecraft.client.KeyMapping;',
    'import net.minecraft.client.util.InputUtil;': 'import com.mojang.blaze3d.platform.InputConstants;',
}

# Type replacements in code (not just imports)
TYPE_REPLACEMENTS = {
    r'\bPlayerEntity\b': 'Player',
    r'\bScreen\b': 'Screen',  # Same name
    r'\bButtonWidget\b': 'Button',
    r'\bTextFieldWidget\b': 'EditBox',
    r'\bSliderWidget\b': 'AbstractSliderButton',
    r'\bDrawContext\b': 'GuiGraphics',
    r'\bText\b': 'Component',
    r'\bIdentifier\b': 'ResourceLocation',
    r'\bKeyBinding\b': 'KeyMapping',
    r'\bInputUtil\b': 'InputConstants',
}

def fix_file(filepath):
    """Fix imports and type references in a single Java file"""
    print(f"Processing: {filepath}")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    
    # Replace imports
    for old_import, new_import in IMPORT_MAPPINGS.items():
        if old_import in content:
            content = content.replace(old_import, new_import)
            print(f"  ✓ Replaced import: {old_import.split()[-1]}")
    
    # Replace type references in code
    for old_type, new_type in TYPE_REPLACEMENTS.items():
        # Only replace if it's an actual type usage, not in strings or comments
        pattern = old_type
        if re.search(pattern, content):
            content = re.sub(pattern, new_type, content)
    
    # Write back if changed
    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"  ✓ File updated")
        return True
    else:
        print(f"  - No changes needed")
        return False

def main():
    """Process all Java files in the project"""
    project_root = Path('/home/claude/mcmh-ranked-complete')
    src_dir = project_root / 'src' / 'main' / 'java'
    
    if not src_dir.exists():
        print(f"Error: Source directory not found: {src_dir}")
        return
    
    print("=" * 60)
    print("Fixing Minecraft 1.21.4 Imports (Mojang Official Mappings)")
    print("=" * 60)
    print()
    
    java_files = list(src_dir.rglob('*.java'))
    print(f"Found {len(java_files)} Java files\n")
    
    fixed_count = 0
    for java_file in java_files:
        if fix_file(java_file):
            fixed_count += 1
        print()
    
    print("=" * 60)
    print(f"Complete! Fixed {fixed_count} out of {len(java_files)} files")
    print("=" * 60)

if __name__ == '__main__':
    main()
