# -*- mode: python ; coding: utf-8 -*-
block_cipher = None

a = Analysis(
    ['main.py'],
    pathex=['.'],
    binaries=[],
    datas=[
        ('app', 'app'),          # HTML + xlsx.bundle.js
    ],
    hiddenimports=[
        'webview',
        'webview.platforms.winforms',
        'clr',
        'tkinter',
        'tkinter.filedialog',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='SCC_SOFT_v4',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,          # UPX OFF — evita falsos positivos de antivirus
    console=False,      # Sin ventana de consola (windowed)
    disable_windowed_traceback=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='app/icon.ico' if __import__('os').path.exists('app/icon.ico') else None,
)
