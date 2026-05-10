from setuptools import setup

APP = ['prompt_manager/main.py']
DATA_FILES = ['prompt_manager/resources/']
OPTIONS = {
    'argv_emulation': True,
    'iconfile': 'prompt_manager/resources/icons/app.icns',
    'plist': {
        'CFBundleName': 'Prompt Manager',
        'CFBundleDisplayName': '提示词管理工具',
        'CFBundleIdentifier': 'com.promptmanager.app',
        'CFBundleVersion': '1.0.0',
        'CFBundleShortVersionString': '1.0.0',
        'CFBundlePackageType': 'APPL',
        'CFBundleExecutable': 'Prompt Manager',
        'LSMinimumSystemVersion': '10.15',
        'NSHighResolutionCapable': True,
        'NSHumanReadableCopyright': 'Copyright © 2024. All rights reserved.',
    }
}

setup(
    app=APP,
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)
