# Cinema 4D PySide6 Integration

A comprehensive guide for integrating PySide6 with Cinema 4D to create custom user interfaces.

## 📋 Table of Contents
- [Introduction](#introduction)
- [Quick Start](#quick-start)
- [Installation Guide](#installation-guide)
- [Usage](#usage)
- [Troubleshooting](#troubleshooting)
- [References](#references)

## Introduction

This project demonstrates how to use PySide6 to create custom UI elements within Cinema 4D. PySide6 provides Python bindings for Qt, enabling you to build professional desktop interfaces for your Cinema 4D plugins and scripts.

## Quick Start

### Prerequisites
- Cinema 4D R25 or later
- Windows 64-bit

### Installation Steps

#### 1. Download Required Packages

Download the following `.whl` files and save them to a custom directory:

| Package | Download Link |
|---------|--------------|
| **PySide6** (6.6.0) | [Qt Official Releases](https://download.qt.io/official_releases/QtForPython/pyside6/) |
| **shiboken6** (6.6.0) | [PyPI](https://pypi.org/project/shiboken6/6.6.0/#files) |
| **PySide6-Addons** (6.6.0) | [PyPI](https://pypi.org/project/PySide6-Addons/6.6.0/#files) |
| **PySide6-Essentials** (6.6.0) | [PyPI](https://pypi.org/project/PySide6-Essentials/6.6.0/#files) |

**File names:**
```
PySide6-6.6.0-cp38-abi3-win_amd64.whl
shiboken6-6.6.0-cp38-abi3-win_amd64.whl
PySide6_Addons-6.6.0-cp38-abi3-win_amd64.whl
PySide6_Essentials-6.6.0-cp38-abi3-win_amd64.whl
```

> **Note:** Rename the `.whl` files to `.zip`, extract them, then place the extracted contents in your custom directory.

![File Placement Example](./place_file.png "place_file")

#### 2. Configure the Script

Open [`Example.py`](Example.py) and update the following paths:

**Replace Cinema 4D installation path:**
```python
# Find this line and update with your Cinema 4D installation path
os.add_dll_directory("YOUR C4D INSTALL PATH")

# Example:
os.add_dll_directory("C:/Program Files/Maxon Cinema 4D R25/resource/modules/python/libs/python39.win64.framework/dlls")
os.add_dll_directory("C:/Program Files/Maxon Cinema 4D 2024/resource/modules/python/libs/win64/dlls")
```

**Replace custom PySide6 path:**
```python
# Find this line and update with your custom path where you extracted the .whl files
c4d_py_path = r'YOUR CUSTOM PATH'

# Example:
c4d_py_path = r'C:/CustomLibs/PySide6'
```

#### 3. Run the Script

1. Open Cinema 4D
2. Open the Script Manager
3. Load and execute [`Example.py`](Example.py)

## Installation Guide

### Method 1: Manual Installation (Recommended for this project)

Follow the [Quick Start](#quick-start) guide above.

### Method 2: Using pip (Alternative)

#### Step 1: Install pip in Cinema 4D

```bash
# Navigate to Cinema 4D's Python directory
cd C:\Programs\Cinema4D\Cinema4d_2024.1.0\resource\modules\python\libs\win64

# Install pip
python.exe -m ensurepip --upgrade
```

**Expected output:**
```
WARNING: Ignoring invalid distribution ~ip (C:\Programs\Cinema4D\Cinema4d_2024.1.0\resource\modules\python\libs\win64\Lib\site-packages)
Looking in links: c:\Users\ALEXAN~1.DJ\AppData\Local\Temp\tmpt2uqtc2v
Requirement already satisfied: setuptools in c:\programs\cinema4d\cinema4d_2024.1.0\resource\modules\python\libs\win64\lib\site-packages (65.5.0)
Processing c:\users\alexandre.dj\appdata\local\temp\tmpt2uqtc2v\pip-23.1.2-py3-none-any.whl
WARNING: Ignoring invalid distribution ~ip (C:\Programs\Cinema4D\Cinema4d_2024.1.0\resource\modules\python\libs\win64\Lib\site-packages)
Installing collected packages: pip
  WARNING: The scripts pip3.11.exe and pip3.exe are installed in 'C:\Programs\Cinema4D\Cinema4d_2024.1.0\resource\modules\python\libs\win64\Scripts' which is not on PATH.
  Consider adding this directory to PATH or, if you prefer to suppress this warning, use --no-warn-script-location.
Successfully installed pip-23.1.2
```

#### Step 2: Install PySide6

```bash
# Navigate to Scripts directory
cd C:\Programs\Cinema4D\Cinema4d_2024.1.0\resource\modules\python\libs\win64\Scripts

# Install PySide6
pip3 install PySide6
```

**Expected output:**
```
Collecting PySide6
  Downloading PySide6-6.6.0-cp38-abi3-win_amd64.whl (7.2 kB)
Collecting shiboken6==6.6.0 (from PySide6)
  Downloading shiboken6-6.6.0-cp38-abi3-win_amd64.whl (1.1 MB)
     ---------------------------------------- 1.1/1.1 MB 16.8 MB/s eta 0:00:00
Collecting PySide6-Essentials==6.6.0 (from PySide6)
  Downloading PySide6_Essentials-6.6.0-cp38-abi3-win_amd64.whl (76.7 MB)
     ---------------------------------------- 76.7/76.7 MB 50.4 MB/s eta 0:00:00
Collecting PySide6-Addons==6.6.0 (from PySide6)
  Downloading PySide6_Addons-6.6.0-cp38-abi3-win_amd64.whl (110.3 MB)
     ---------------------------------------- 110.3/110.3 MB 38.5 MB/s eta 0:00:00
Installing collected packages: shiboken6, PySide6-Essentials, PySide6-Addons, PySide6
  WARNING: The scripts pyside6-assistant.exe, pyside6-deploy.exe, pyside6-designer.exe, pyside6-genpyi.exe, pyside6-linguist.exe, pyside6-lrelease.exe, pyside6-lupdate.exe, pyside6-metaobjectdump.exe, pyside6-project.exe, pyside6-qml.exe, pyside6-qmlcachegen.exe, pyside6-qmlformat.exe, pyside6-qmlimportscanner.exe, pyside6-qmllint.exe, pyside6-qmlls.exe, pyside6-qmltyperegistrar.exe, pyside6-qtpy2cpp.exe, pyside6-rcc.exe and pyside6-uic.exe are installed in 'C:\Programs\Cinema4D\Cinema4d_2024.1.0\resource\modules\python\libs\win64\Scripts' which is not on PATH.
  Consider adding this directory to PATH or, if you prefer to suppress this warning, use --no-warn-script-location.
Successfully installed PySide6-6.6.0 PySide6-Addons-6.6.0 PySide6-Essentials-6.6.0 shiboken6-6.6.0
```

## Usage

### Testing PySide6 Installation

Open Cinema 4D's Python console (`c4dpy.exe`) and run:

```python
import os
os.add_dll_directory("C:/Program Files/Maxon Cinema 4D 2024/resource/modules/python/libs/win64/dlls")
from PySide6 import QtWidgets
app = QtWidgets.QApplication([])
import sys
sys.exit(QtWidgets.QDialog().exec())
```

**Expected output:**
```
❯ & 'C:\Program Files\Maxon Cinema 4D 2024\c4dpy.exe'
Welcome to the world of C4D and Python 3.11.4 (pipelines/893915622:c23be21, Jun  8 2023, 15:31:26) [MSC v.1929 64 bit (AMD64)] (c) 2023
```

A Qt dialog window should appear, confirming successful installation.

## Troubleshooting

### Common Issues

**Import Error: DLL load failed**
- Ensure `os.add_dll_directory()` points to the correct Cinema 4D DLL directory
- Verify all four PySide6 packages are properly extracted/installed

**Module Not Found**
- Check that the `c4d_py_path` variable points to the correct directory containing PySide6
- Verify the `.whl` files were properly extracted

**Version Compatibility**
- This guide uses PySide6 6.6.0 with Cinema 4D 2024
- For other Cinema 4D versions, adjust Python version accordingly

## References

- [GitHub Issue: Installing PySide6 in Cinema 4D](https://github.com/danbradham/wheels/issues/4) - Helpful discussion on PySide6 installation challenges
- [PySide6 Official Documentation](https://doc.qt.io/qtforpython/)
- [Cinema 4D Python SDK](https://developers.maxon.net/docs/Cinema4DPythonSDK/html/)

## License

This project is provided as-is for educational purposes.

---

**Contributions welcome!** If you encounter issues or have improvements, please open an issue or pull request.