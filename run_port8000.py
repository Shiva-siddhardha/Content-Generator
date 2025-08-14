#!/usr/bin/env python3
"""
Run the AI Social Media Content Generator on port 8000
"""
from working_app import app

if __name__ == '__main__':
    print("🚀 Starting AI Social Media Content Generator on PORT 8000...")
    print("📍 URL: http://localhost:8000")
    print("🎨 Real image generation enabled!")
    print("🔍 Console logs will be visible!")
    print("-" * 50)
    
    app.run(debug=True, host='127.0.0.1', port=8000, use_reloader=False)
