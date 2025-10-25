#!/usr/bin/env python3
"""
CrepixAI Startup Script
Run this to start the CrepixAI application
"""

import subprocess
import sys
import os
import time

def check_requirements():
    """Check if required packages are installed"""
    try:
        import flask
        print("✅ Flask is installed")
        return True
    except ImportError:
        print("❌ Flask not found. Installing requirements...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
            print("✅ Requirements installed successfully")
            return True
        except subprocess.CalledProcessError:
            print("❌ Failed to install requirements")
            return False

def start_app():
    """Start the CrepixAI Flask application"""
    print("🚀 Starting CrepixAI - Advanced AI Startup & Branding Assistant")
    print("=" * 60)
    
    # Check if we're in the right directory
    if not os.path.exists("app.py"):
        print("❌ app.py not found. Make sure you're in the CrepixAI directory")
        return False
    
    # Check requirements
    if not check_requirements():
        return False
    
    print("🌐 Starting Flask development server...")
    print("📍 Application will be available at: http://localhost:5000")
    print("🛑 Press Ctrl+C to stop the server")
    print("=" * 60)
    
    try:
        # Start the Flask app
        subprocess.run([sys.executable, "app.py"])
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        return False
    
    return True

if __name__ == "__main__":
    start_app()

