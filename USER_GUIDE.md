# D&D Combat Simulator — User Guide

This guide explains two ways to run the combat simulator:

1. **Python version:** install Python once, run the setup script once, then launch the simulator.
2. **EXE version:** use the prebuilt application folder. Python is not required.

The monster database is stored separately from the program. Do not delete or rename it.

---

## Option A — Run with Python

### 1. Install Python

Install Python 3.10 or newer for Windows. During installation, enable the option to add Python to PATH if the installer offers it.

### 2. Set up the project

Extract the project folder somewhere convenient.

Open the project folder in File Explorer. In the address bar, type `powershell` and press Enter. A PowerShell window will open in that folder.

Run:

```powershell
python setup_dependencies.py
```

This creates a local `.venv` folder and installs the libraries needed by the combat simulator and its EXE builder. You only need to do this once per copy of the project.

### 3. Launch the simulator

You can now double-click:

`run_combat_sim.bat`

Alternatively, from PowerShell run:

```powershell
.venv\Scripts\python.exe run_combat_sim.py
```

### 4. Update the program

If the project code changes, run the setup script again only if dependencies have changed. To use a newer monster database, replace the CSV/TSV files in the database folder.

---

## Option B — Run the prebuilt EXE

1. Extract the distributed ZIP file.
2. Open the `combat_sim_master` folder.
3. Double-click `combat_sim_master.exe`.

**Important:** Keep the whole folder together. Do not move the EXE away from its `monsters_all_stats_homebrew` folder.

The EXE distribution does not require Python to be installed.

---

## Monster database

The simulator expects this folder layout:

```text
combat_sim_master/
├── combat_sim_master.exe
└── monsters_all_stats_homebrew/
    ├── monsters_all_stats_homebrew.csv
    └── monsters_all_stats_homebrew.tsv
```

The Python/source version instead reads the database from:

```text
shwifty_dnd_repo/
└── sheets/
    └── monsters_all_stats_homebrew/
        ├── monsters_all_stats_homebrew.csv
        └── monsters_all_stats_homebrew.tsv
```

The simulator tries the CSV first. If the CSV is missing, it tries the TSV. CSV files are comma-separated; TSV files are tab-separated.

The two files should contain the same data. If you update one, update the other too. The simulator reads one file; it does not merge them.

---

## Building your own EXE (developers)

You need Python installed and the project setup completed.

From the repository root, run:

```powershell
.venv\Scripts\python.exe build_exe.py
```

The build script creates:

```text
built_programs/
└── combat_sim_master/
    ├── combat_sim_master.exe
    ├── _internal/
    └── monsters_all_stats_homebrew/
        ├── monsters_all_stats_homebrew.csv
        └── monsters_all_stats_homebrew.tsv
```

To distribute the program, ZIP the **entire** `built_programs/combat_sim_master` folder. Do not distribute only the EXE; PyInstaller's support files and the database folder are required.

---

## Troubleshooting

### `'python' is not recognized`

Python is not installed, or it was not added to PATH. Install Python and reopen PowerShell.

### The setup script says a dependency could not be installed

Check that the computer has an internet connection, then run:

```powershell
python setup_dependencies.py
```

### The EXE says it cannot find the monster database

Make sure the `monsters_all_stats_homebrew` folder is beside the EXE and contains at least one correctly named database file.

### The EXE does not start or closes immediately

Run it from a PowerShell window so the error remains visible. Open PowerShell in the extracted `combat_sim_master` folder and run:

```powershell
.\combat_sim_master.exe
```

If the error persists, send the complete error text to the person who distributed the program.

---

## Notes

- The `.venv` folder is only needed for the Python/developer version.
- The `build` folder is temporary build output.
- The `built_programs/combat_sim_master` folder is the distributable EXE application.
- Keep the CSV and TSV copies synchronized when editing monster data.
