"""Launch the D&D combat simulator from the repository root."""

from pathlib import Path
import runpy
import sys

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
sys.path.insert(0, str(SRC))

runpy.run_module(
    "A_GUI_programs.combat_sim.combat_sim_master",
    run_name="__main__"
)
