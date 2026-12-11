"""Create the project's virtual environment and install combat-sim tools."""

from pathlib import Path
import subprocess
import sys
import venv

ROOT = Path(__file__).resolve().parent
VENV_DIR = ROOT / ".venv"
REQUIREMENTS = ROOT / "requirements-combat-sim.txt"

def main():
    if sys.version_info < (3, 10):
        print("Python 3.10 or newer is required.")
        raise SystemExit(1)

    print("Creating the project's virtual environment...")
    venv.EnvBuilder(with_pip=True).create(VENV_DIR)

    if sys.platform == "win32":
        python = VENV_DIR / "Scripts" / "python.exe"
    else:
        python = VENV_DIR / "bin" / "python"

    print("Updating pip...")
    subprocess.check_call([str(python), "-m", "pip", "install", "--upgrade", "pip"])

    print("Installing combat simulator dependencies...")
    subprocess.check_call([
        str(python), "-m", "pip", "install", "-r", str(REQUIREMENTS)
    ])

    print("Installing PyInstaller (used only to build the EXE)...")
    subprocess.check_call([str(python), "-m", "pip", "install", "pyinstaller"])

    print()
    print("Setup complete!")
    if sys.platform == "win32":
        print("To run the simulator: double-click run_combat_sim.bat")
        print("To build the EXE: run .venv\\\\Scripts\\\\python.exe build_exe.py")
    else:
        print("Run the simulator with: .venv/bin/python run_combat_sim.py")
        print("Build the EXE with: .venv/bin/python build_exe.py")

if __name__ == "__main__":
    main()
