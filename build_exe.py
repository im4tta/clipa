import PyInstaller.__main__
import os

# Build the executable
PyInstaller.__main__.run([
    'main.py',
    '--name=ClipboardManager',
    '--onefile',
    '--windowed',
    '--icon=app_icon.ico',
    '--add-data=NotoSansKhmer.ttf;.',
    '--add-data=app_icon.ico;.',
    '--clean',
    '--noconfirm',
])

print("\n✓ Build complete! Check the 'dist' folder for ClipboardManager.exe")
