#!/usr/bin/env python3
"""
CrepixAI API Key Setup Script
Helps users configure their OpenAI API key easily
"""

import os
import sys

def setup_api_key():
    """Interactive setup for OpenAI API key"""
    print("🚀 CrepixAI API Key Setup")
    print("=" * 40)
    print()
    
    # Check if API key is already set
    current_key = os.getenv("OPENAI_API_KEY")
    if current_key and current_key != "YOUR_API_KEY_HERE":
        print(f"✅ API Key already set: {current_key[:10]}...")
        print("You're ready to use AI-powered features!")
        return True
    
    print("To use AI-powered features, you need an OpenAI API key.")
    print("Get yours at: https://platform.openai.com/account/api-keys")
    print()
    
    # Get API key from user
    api_key = input("Enter your OpenAI API key (or press Enter to skip): ").strip()
    
    if not api_key:
        print("⚠️  Skipping API key setup. You can still use CrepixAI in local mode.")
        print("   To add your API key later, run: set OPENAI_API_KEY=your-key-here")
        return False
    
    # Validate API key format
    if not api_key.startswith("sk-"):
        print("❌ Invalid API key format. OpenAI keys start with 'sk-'")
        return False
    
    # Set environment variable for current session
    os.environ["OPENAI_API_KEY"] = api_key
    print("✅ API key set for current session!")
    
    # Create .env file for persistence
    try:
        with open(".env", "w") as f:
            f.write(f"OPENAI_API_KEY={api_key}\n")
        print("✅ API key saved to .env file for future sessions!")
    except Exception as e:
        print(f"⚠️  Could not save to .env file: {e}")
        print("   You'll need to set the environment variable manually each time.")
    
    print()
    print("🎉 Setup complete! Run 'python app.py' to start CrepixAI with AI features!")
    return True

def check_dependencies():
    """Check if required packages are installed"""
    print("🔍 Checking dependencies...")
    
    try:
        import flask
        print("✅ Flask installed")
    except ImportError:
        print("❌ Flask not found. Installing...")
        os.system("pip install flask")
    
    try:
        import openai
        print("✅ OpenAI installed")
    except ImportError:
        print("❌ OpenAI not found. Installing...")
        os.system("pip install openai")
    
    print()

def main():
    """Main setup function"""
    print("Welcome to CrepixAI Setup! 🚀")
    print()
    
    # Check dependencies
    check_dependencies()
    
    # Setup API key
    setup_api_key()
    
    print()
    print("🚀 Ready to launch CrepixAI!")
    print("Run: python app.py")
    print("Then open: http://localhost:5000")

if __name__ == "__main__":
    main()
