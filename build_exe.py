"""Build a Windows onedir EXE and copy its external monster database."""

from pathlib import Path
import os
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
VENV_PYTHON = (
    ROOT / ".venv" / "Scripts" / "python.exe"
    if os.name == "nt"
    else ROOT / ".venv" / "bin" / "python"
)
ENTRY_POINT = SRC / "A_GUI_programs" / "combat_sim" / "combat_sim_master.py"
PRESET_LISTS = SRC / "A_GUI_programs" / "combat_sim" / "monster_list_of_dicts_folder"
DATABASE_SOURCE = ROOT / "sheets" / "monsters_all_stats_homebrew"
OUTPUT_ROOT = ROOT / "built_programs"
APP_OUTPUT = OUTPUT_ROOT / "combat_sim_master"

def main():
    if not VENV_PYTHON.is_file():
        print("The project environment is missing.")
        print("Run: python setup_dependencies.py")
        raise SystemExit(1)

    if not DATABASE_SOURCE.is_dir():
        print(f"Monster database folder not found: {DATABASE_SOURCE}")
        raise SystemExit(1)

    for extension in (".csv", ".tsv"):
        expected = DATABASE_SOURCE / f"monsters_all_stats_homebrew{extension}"
        if not expected.is_file():
            print(f"Required database file is missing: {expected}")
            raise SystemExit(1)

    if APP_OUTPUT.exists():
        shutil.rmtree(APP_OUTPUT)
    OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)

    add_data = f"{PRESET_LISTS}{os.pathsep}A_GUI_programs/combat_sim/monster_list_of_dicts_folder"

    command = [
        str(VENV_PYTHON), "-m", "PyInstaller",
        "--noconfirm",
        "--clean",
        "--onedir",
        "--console",
        "--name", "combat_sim_master",
        "--paths", str(SRC),
        "--add-data", add_data,
        "--distpath", str(OUTPUT_ROOT),
        "--workpath", str(ROOT / "build" / "pyinstaller"),
        str(ENTRY_POINT),
    ]

    print("Building the combat simulator...")
    subprocess.check_call(command, cwd=SRC)

    # Keep the database as normal files beside the executable.
    database_output = APP_OUTPUT / "monsters_all_stats_homebrew"
    shutil.copytree(DATABASE_SOURCE, database_output)

    print()
    print("Build complete!")
    print(f"Executable: {APP_OUTPUT / 'combat_sim_master.exe'}")
    print(f"Database:   {database_output}")
    print()
    print("Distribute the entire 'combat_sim_master' folder, not just the EXE.")

if __name__ == "__main__":
    main()
