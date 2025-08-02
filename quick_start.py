#!/usr/bin/env python3
"""
Quick Start Script for Local AI Assistant
Automates the setup process and checks prerequisites
"""

import subprocess
import sys
import os
import platform


def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {description} completed successfully")
            return True
        else:
            print(f"❌ {description} failed: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Error during {description}: {str(e)}")
        return False


def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major == 3 and version.minor >= 8:
        print(f"✅ Python {version.major}.{version.minor} is compatible")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor} is not supported. Need Python 3.8+")
        return False


def check_ollama():
    """Check if Ollama is installed and running"""
    print("🔍 Checking Ollama installation...")

    # Check if ollama command exists
    result = subprocess.run("ollama --version", shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print("❌ Ollama is not installed")
        print("📥 Please install Ollama from https://ollama.ai")
        return False

    print(f"✅ Ollama found: {result.stdout.strip()}")

    # Check if any models are available
    result = subprocess.run("ollama list", shell=True, capture_output=True, text=True)
    if "deepseek-r1:1.5b" in result.stdout or "llama3.2" in result.stdout:
        print("✅ Compatible AI model found")
        return True
    else:
        print("⚠️  No compatible models found")
        return False


def download_model():
    """Download recommended AI model"""
    print("\n🤖 AI Model Setup")
    print("Available models:")
    print("1. DeepSeek R1 (1.5B) - Recommended, smaller download")
    print("2. Llama 3.2 (3B) - Alternative option")

    choice = input("\nEnter your choice (1 or 2): ").strip()

    if choice == "1":
        model = "deepseek-r1:1.5b"
    elif choice == "2":
        model = "llama3.2"
    else:
        print("Invalid choice, using DeepSeek R1...")
        model = "deepseek-r1:1.5b"

    print(f"📥 Downloading {model}...")
    print("⚠️  This may take several minutes depending on your internet speed")

    return run_command(f"ollama pull {model}", f"Downloading {model}")


def setup_virtual_environment():
    """Create and setup virtual environment"""
    if not os.path.exists("venv"):
        if not run_command(f"{sys.executable} -m venv venv", "Creating virtual environment"):
            return False

    # Determine activation script path
    if platform.system() == "Windows":
        activate_script = "venv\\Scripts\\activate"
        pip_path = "venv\\Scripts\\pip"
    else:
        activate_script = "venv/bin/activate"
        pip_path = "venv/bin/pip"

    # Install requirements
    return run_command(f"{pip_path} install -r requirements.txt", "Installing Python packages")


def create_requirements_if_missing():
    """Create requirements.txt if it doesn't exist"""
    if not os.path.exists("requirements.txt"):
        requirements = """streamlit==1.28.1
langchain==0.1.0
langchain-ollama==0.1.0
python-dotenv==1.0.0"""

        with open("requirements.txt", "w") as f:
            f.write(requirements)
        print("✅ Created requirements.txt")


def main():
    print("🚀 Local AI Assistant - Quick Start Setup")
    print("=" * 50)

    # Check prerequisites
    if not check_python_version():
        sys.exit(1)

    has_ollama = check_ollama()

    if not has_ollama:
        print("\n❌ Setup cannot continue without Ollama")
        print("Please install Ollama first: https://ollama.ai")
        sys.exit(1)

    # Check if we need to download a model
    result = subprocess.run("ollama list", shell=True, capture_output=True, text=True)
    needs_model = not ("deepseek-r1:1.5b" in result.stdout or "llama3.2" in result.stdout)

    if needs_model:
        if not download_model():
            print("❌ Failed to download AI model")
            sys.exit(1)

    # Setup Python environment
    create_requirements_if_missing()

    if not setup_virtual_environment():
        print("❌ Failed to setup Python environment")
        sys.exit(1)

    print("\n🎉 Setup completed successfully!")
    print("\n🚀 To start your AI Assistant:")

    if platform.system() == "Windows":
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")

    print("   streamlit run app.py")
    print("\n🔒 Your AI assistant will run completely offline and private!")


if __name__ == "__main__":
    main()