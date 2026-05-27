
# -*- mode: python ; coding: utf-8 -*-

a = Analysis(
    ['src/executor/main.py'],
    pathex=['src'],
    binaries=[],
    datas=[
        ('src/executor/assets', 'executor/assets'),
    ],
    hiddenimports=hiddenimports,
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
    name='executor',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,
    onefile=True
)
