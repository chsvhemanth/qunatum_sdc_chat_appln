"""
Setup and installation guide for the Quantum Superdense Coding Chat Application.
Run this script to validate your installation.
"""

import sys
import subprocess


def check_python_version():
    """Check if Python version is 3.8 or higher."""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"❌ Python 3.8+ required. You have Python {version.major}.{version.minor}")
        return False
    print(f"✅ Python {version.major}.{version.minor} OK")
    return True


def check_module(module_name, import_name=None):
    """Check if a module is installed."""
    if import_name is None:
        import_name = module_name
    
    try:
        __import__(import_name)
        print(f"✅ {module_name} installed")
        return True
    except ImportError:
        print(f"❌ {module_name} not found")
        return False


def install_requirements():
    """Install requirements from requirements.txt."""
    print("\n📦 Installing requirements...")
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ])
        print("✅ Requirements installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install requirements")
        return False


def main():
    """Run setup checks."""
    print("=" * 60)
    print("🌐 Quantum Superdense Coding Chat - Setup Verification")
    print("=" * 60)
    
    # Check Python version
    print("\n1️⃣ Checking Python version...")
    if not check_python_version():
        print("\n❌ Please install Python 3.8 or higher")
        return False
    
    # Check if requirements are installed
    print("\n2️⃣ Checking installed packages...")
    packages = [
        ("Streamlit", "streamlit"),
        ("Qiskit", "qiskit"),
        ("Qiskit Aer", "qiskit_aer"),
        ("Matplotlib", "matplotlib"),
        ("NumPy", "numpy"),
    ]
    
    all_ok = True
    for pkg_name, import_name in packages:
        if not check_module(pkg_name, import_name):
            all_ok = False
    
    if not all_ok:
        print("\n📥 Some packages are missing. Installing...")
        if not install_requirements():
            return False
        print("\n2️⃣ Re-checking installed packages...")
        all_ok = True
        for pkg_name, import_name in packages:
            if not check_module(pkg_name, import_name):
                all_ok = False
    
    if not all_ok:
        print("\n❌ Some packages could not be installed")
        return False
    
    # Summary
    print("\n" + "=" * 60)
    print("✅ Setup verification complete!")
    print("=" * 60)
    print("\n📝 To start the application, run:")
    print("   streamlit run main.py")
    print("\n💡 Tips:")
    print("   - Open chat in two browser tabs for two-user experience")
    print("   - Use Visualization tab to understand quantum mechanics")
    print("   - Messages are stored in memory only (lost on restart)")
    print("\n" + "=" * 60)
    
    return True


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
