# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['C:/Users/dunca/Desktop/code_files/0 perssonal/python_projects/shwifty_dnd_repo/src/A_GUI_programs/combat_sim/combat_sim_master.py'],
    pathex=['C:/Users/dunca/Desktop/code_files/0 perssonal/python_projects/shwifty_dnd_repo/src'],
    binaries=[],
    datas=[('C:/Users/dunca/Desktop/code_files/0 perssonal/python_projects/shwifty_dnd_repo/src/A_GUI_programs/combat_sim/monster_list_of_dicts_folder', 'A_GUI_programs/combat_sim/monster_list_of_dicts_folder')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='combat_sim_master',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='combat_sim_master',
)
