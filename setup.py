#!/usr/bin/env python3
"""
Setup script for AI Interview Bot

This script helps set up the AI Interview Bot project by:
1. Creating necessary directories
2. Installing dependencies
3. Setting up environment files
"""

import os
import subprocess
import sys
from pathlib import Path

def run_command(command, cwd=None, shell=True):
    """Run a shell command and return the result"""
    try:
        result = subprocess.run(
            command,
            cwd=cwd,
            shell=shell,
            capture_output=True,
            text=True
        )
        if result.returncode != 0:
            print(f"Error running command: {command}")
            print(f"Error: {result.stderr}")
            return False
        return True
    except Exception as e:
        print(f"Exception running command {command}: {e}")
        return False

def setup_backend():
    """Set up the backend environment"""
    print("Setting up backend...")
    
    backend_dir = Path("backend")
    
    # Create virtual environment
    if not (backend_dir / "venv").exists():
        print("Creating virtual environment...")
        if not run_command([sys.executable, "-m", "venv", "venv"], cwd=backend_dir):
            print("Failed to create virtual environment")
            return False
    
    # Install dependencies
    print("Installing backend dependencies...")
    pip_cmd = "venv\\Scripts\\pip" if os.name == 'nt' else "venv/bin/pip"
    if not run_command([pip_cmd, "install", "-r", "requirements.txt"], cwd=backend_dir):
        print("Failed to install backend dependencies")
        return False
    
    # Create .env file if it doesn't exist
    env_file = backend_dir / ".env"
    if not env_file.exists():
        print("Creating .env file...")
        with open(env_file, 'w') as f:
            f.write("OPENAI_API_KEY=your_openai_api_key_here\n")
            f.write("FLASK_ENV=development\n")
            f.write("FLASK_DEBUG=True\n")
        print("Created .env file. Please add your OpenAI API key.")
    
    print("Backend setup complete!")
    return True

def setup_frontend():
    """Set up the frontend environment"""
    print("Setting up frontend...")
    
    frontend_dir = Path("frontend")
    
    # Check if npm is available
    try:
        subprocess.run(["npm", "--version"], capture_output=True, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("npm is not available. Please install Node.js and npm first.")
        return False
    
    # Install dependencies
    print("Installing frontend dependencies...")
    if not run_command(["npm", "install"], cwd=frontend_dir):
        print("Failed to install frontend dependencies")
        return False
    
    print("Frontend setup complete!")
    return True

def main():
    """Main setup function"""
    print("AI Interview Bot Setup")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not Path("README.md").exists():
        print("Please run this script from the ai-interview-bot root directory")
        sys.exit(1)
    
    # Setup backend
    if not setup_backend():
        print("Backend setup failed!")
        sys.exit(1)
    
    # Setup frontend
    if not setup_frontend():
        print("Frontend setup failed!")
        sys.exit(1)
    
    print("\n" + "=" * 50)
    print("Setup complete!")
    print("\nNext steps:")
    print("1. Add your OpenAI API key to backend/.env")
    print("2. Start the backend: cd backend && python app.py")
    print("3. Start the frontend: cd frontend && npm start")
    print("\nThe application will be available at http://localhost:3000")

if __name__ == "__main__":
    main()
