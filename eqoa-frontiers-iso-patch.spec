# -*- mode: python ; coding: utf-8 -*-
# Cross-platform one-file build for the EQOA Frontiers ISO patcher.
# Bundles the key-derivation engine + DES helper INTO the exe so option 4
# (memory-card .ENC -> .AUT) can run when frozen. Without these datas the
# frozen exe has no engine to run and every module derivation fails.
#
# Works identically on Windows, Linux and macOS (no per-OS --add-data
# separator to worry about). Build with:  pyinstaller eqoa-frontiers-iso-patch.spec

a = Analysis(
    ['EQOA Frontiers ISO Patch.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('eqoa_emu_byok.py', '.'),
        ('pydes_min.py', '.'),
    ],
    hiddenimports=['zlib', 'collections', 'importlib.util', 'runpy', 'math', 'tempfile'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='eqoa-frontiers-iso-patch',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
