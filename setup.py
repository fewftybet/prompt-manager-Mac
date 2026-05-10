from setuptools import setup, find_packages

APP = ['prompt_manager/main.py']

OPTIONS = {
    'argv_emulation': False,
    'semi_standalone': True,  # 使用系统 Python，大幅减小体积
    'site_packages': False,   # 不包含 site-packages
    'plist': {
        'CFBundleName': 'Prompt Manager',
        'CFBundleDisplayName': '提示词管理工具',
        'CFBundleIdentifier': 'com.promptmanager.app',
        'CFBundleVersion': '1.0.0',
        'CFBundleShortVersionString': '1.0.0',
        'LSMinimumSystemVersion': '10.15',
        'NSHighResolutionCapable': True,
        'NSRequiresAquaSystemAppearance': True,
        'NSHumanReadableCopyright': '© 2026 Prompt Manager',
        'CFBundleIconFile': 'app.icns',
    },
    'packages': ['prompt_manager'],
    'includes': [
        'PyQt6.QtWidgets',
        'PyQt6.QtCore',
        'PyQt6.QtGui',
    ],
    'excludes': [
        'tkinter', 'unittest', 'test', 'pytest', 'doctest', 'pdb',
        'numpy', 'scipy', 'pandas', 'matplotlib',
        'PIL', 'pillow', 'cv2', 'opencv',
        'lxml', 'html5lib', 'bs4',
        'requests', 'urllib3', 'certifi',
        'cryptography', 'ssl', 'hashlib',
        'email', 'xmlrpc', 'http', 'ftplib', 'smtplib',
        'multiprocessing', 'concurrent', 'asyncio',
        'distutils', 'setuptools', 'pkg_resources',
        'pydoc', 'compileall', 'lib2to3', 'ensurepip',
        'idlelib', 'turtledemo', 'turtle',
        'py2app', 'macholib', 'altgraph',
        'markdown', 'markupsafe', 'jinja2',
    ],
    'optimize': 2,
    'strip': True,
}

setup(
    name='Prompt Manager',
    app=APP,
    packages=find_packages(),
    package_data={
        'prompt_manager': [
            'resources/styles/*.qss',
            'resources/data/*.json',
            'resources/icons/*.icns',
        ],
    },
    options={'py2app': OPTIONS},
)
