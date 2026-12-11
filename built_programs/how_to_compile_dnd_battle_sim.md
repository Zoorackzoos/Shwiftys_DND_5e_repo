# Building the D&D Combat Simulator

From the repository root:

1. Run `python setup_dependencies.py` once.
2. Run `.venv\\Scripts\\python.exe build_exe.py`.
3. When the build finishes, distribute the entire `built_programs/combat_sim_master` folder as a ZIP.

The build uses PyInstaller's **onedir** mode. The executable is not a single self-contained file: PyInstaller creates an `_internal` support folder, and the monster database remains a separate `monsters_all_stats_homebrew` folder beside the executable.

The database is copied from `sheets/monsters_all_stats_homebrew` during the build. The executable looks for that database folder beside itself and prefers the CSV, falling back to the TSV if the CSV is missing.

Do not distribute only `combat_sim_master.exe`; distribute the whole `combat_sim_master` folder.
