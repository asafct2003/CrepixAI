"""
CrepixAI Configuration
Set your OpenAI API key here or as an environment variable
"""

import os

# OpenAI Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "YOUR_API_KEY_HERE")

# Flask Configuration
FLASK_DEBUG = True
FLASK_HOST = "0.0.0.0"
FLASK_PORT = 5000

# Application Settings
APP_NAME = "CrepixAI"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = "Advanced AI Startup & Branding Assistant"

# AI Model Settings
DEFAULT_MODEL = "gpt-3.5-turbo"
MAX_TOKENS = 1000
TEMPERATURE = 0.8

# Instructions for setting up OpenAI API Key:
"""
To use AI-powered features:

1. Get your API key from: https://platform.openai.com/account/api-keys
2. Set it as an environment variable:
   - Windows: set OPENAI_API_KEY=sk-your-key-here
   - Mac/Linux: export OPENAI_API_KEY=sk-your-key-here
3. Or replace "YOUR_API_KEY_HERE" in this file with your actual key

Example:
OPENAI_API_KEY = "sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
"""
