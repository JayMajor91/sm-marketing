#!/usr/bin/env python3
"""
Setup script for Social Media Manager
"""

import os
import sys
import subprocess

def run_command(command):
    """Run a shell command and return success status"""
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        return True, result.stdout
    except subprocess.CalledProcessError as e:
        return False, e.stderr

def main():
    print("🚀 Setting up Social Media Manager...")
    
    # Create output directory
    os.makedirs('output', exist_ok=True)
    print("✓ Created output directory")
    
    # Install dependencies
    print("\n📦 Installing dependencies...")
    success, output = run_command("pip install -r requirements.txt")
    if success:
        print("✓ Dependencies installed successfully")
    else:
        print(f"✗ Failed to install dependencies: {output}")
        return
    
    # Make scripts executable
    scripts = [
        'content_generator.py',
        'content_calendar.py',
        'caption_optimizer.py',
        'hashtag_researcher.py',
        'social_manager.py'
    ]
    
    for script in scripts:
        if os.path.exists(script):
            os.chmod(script, 0o755)
            print(f"✓ Made {script} executable")
    
    # Check if .env exists
    if not os.path.exists('.env'):
        print("\n⚠️  Creating .env file from template...")
        if os.path.exists('.env.example'):
            run_command("cp .env.example .env")
            print("✓ Created .env file")
            print("📝 Please edit .env and add your OpenAI API key")
        else:
            print("✗ .env.example not found")
    else:
        print("✓ .env file already exists")
    
    # Test the installation
    print("\n🧪 Testing installation...")
    success, output = run_command("python3 social_manager.py status")
    if success:
        print("✓ Installation test passed")
    else:
        print(f"⚠️  Installation test warning: {output}")
    
    print("\n🎉 Setup complete!")
    print("\nNext steps:")
    print("1. Edit .env and add your OpenAI API key")
    print("2. Run: python3 social_manager.py status --check-key")
    print("3. Try: python3 social_manager.py generate 'AI tips' instagram post")

if __name__ == '__main__':
    main()