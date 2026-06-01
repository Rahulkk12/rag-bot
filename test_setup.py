import os
import sys
from dotenv import load_dotenv

# Fix Windows terminal encoding so special characters print correctly
sys.stdout.reconfigure(encoding='utf-8')

# Load environment variables from the .env file in this directory
load_dotenv()

def test_setup():
    print("=== Research Agent Setup Verification ===")
    
    # 1. Check if .env was loaded and variables exist
    anthropic_key = os.getenv("ANTHROPIC_API_KEY")
    tavily_key = os.getenv("TAVILY_API_KEY")
    
    print("\n1. Checking Environment Variables...")
    
    errors = []
    
    if not anthropic_key:
        print("[FAIL] ANTHROPIC_API_KEY: Not found in environment!")
        errors.append("Missing ANTHROPIC_API_KEY")
    elif anthropic_key == "your_anthropic_api_key_here":
        print("[FAIL] ANTHROPIC_API_KEY: Still set to placeholder! Replace it with your real key.")
        errors.append("Placeholder ANTHROPIC_API_KEY")
    else:
        print(f"[ OK ] ANTHROPIC_API_KEY: Found (starts with '{anthropic_key[:8]}...')")
        
    if not tavily_key:
        print("[FAIL] TAVILY_API_KEY: Not found in environment!")
        errors.append("Missing TAVILY_API_KEY")
    elif tavily_key == "your_tavily_api_key_here":
        print("[FAIL] TAVILY_API_KEY: Still set to placeholder! Replace it with your real key.")
        errors.append("Placeholder TAVILY_API_KEY")
    else:
        print(f"[ OK ] TAVILY_API_KEY: Found (starts with '{tavily_key[:7]}...')")
        
    # 2. Try importing required libraries to ensure they are installed correctly
    print("\n2. Checking Installed Packages...")
    try:
        import anthropic
        print("[ OK ] anthropic library imported successfully!")
    except ImportError:
        print("[FAIL] anthropic library NOT found! Run: pip install -r requirements.txt")
        errors.append("anthropic import failed")
        
    try:
        from tavily import TavilyClient
        print("[ OK ] tavily-python library imported successfully!")
    except ImportError:
        print("[FAIL] tavily-python NOT found! Run: pip install -r requirements.txt")
        errors.append("tavily-python import failed")
        
    try:
        import gradio
        print("[ OK ] gradio library imported successfully!")
    except ImportError:
        print("[FAIL] gradio NOT found! Run: pip install -r requirements.txt")
        errors.append("gradio import failed")
        
    try:
        import fastapi
        print("[ OK ] fastapi library imported successfully!")
    except ImportError:
        print("[FAIL] fastapi NOT found! Run: pip install -r requirements.txt")
        errors.append("fastapi import failed")
        
    # 3. Overall status
    print("\n=== Result ===")
    if errors:
        print(f"[!!] Setup is NOT complete. Found {len(errors)} issue(s):")
        for err in errors:
            print(f"  - {err}")
        print("\nPlease fix the issues above and run this script again.")
    else:
        print("*** SUCCESS! Everything is correctly configured! ***")
        print("You are fully ready for Level 2!")

if __name__ == "__main__":
    test_setup()
