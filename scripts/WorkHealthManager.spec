# -*- mode: python ; coding: utf-8 -*-
"""
PyInstaller spec file for Work Health Manager
Builds a standalone Windows executable with all resources
"""

import os
from PyInstaller.utils.hooks import collect_data_files, collect_submodules

# Application name
app_name = 'WorkHealthManager'

# Get the base path (project root, one level up from scripts/)
block_cipher = None
spec_dir = os.path.dirname(os.path.abspath(SPEC))
base_path = os.path.dirname(spec_dir)  # Go up from scripts/ to project root

# Collect all necessary data files
datas = [
    (os.path.join(base_path, 'resources/styles/*.qss'), 'resources/styles'),
]

# Hidden imports that PyInstaller might miss
hiddenimports = [
    'plyer.platforms.win.notification',
    'peewee',
    'schedule',
    'darkdetect',
    'PyQt5.QtCore',
    'PyQt5.QtGui',
    'PyQt5.QtWidgets',
]

# Analysis - what files to include
a = Analysis(
    [os.path.join(base_path, 'src/main.py')],
    pathex=[base_path],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        'matplotlib',
        'numpy',
        'pandas',
        'scipy',
        'PIL',
        'tkinter',
    ],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

# PYZ - Python zip archive
pyz = PYZ(
    a.pure,
    a.zipped_data,
    cipher=block_cipher
)

# EXE - Executable configuration (onedir mode for better compatibility)
exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name=app_name,
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,  # No console window (windowed mode)
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    # icon='resources/icons/app_icon.ico',  # Uncomment when icon is available
)

# COLLECT - Create distribution folder with all dependencies
coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name=app_name,
)
