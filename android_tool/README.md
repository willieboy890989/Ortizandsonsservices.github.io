# Android Developer Tool

This is a command-line tool to help you debug, test, and modify apps on your Android devices.

## Prerequisites

- Python 3.6+
- Android Debug Bridge (`adb`) installed and in your system's PATH.

## Features

- **List connected devices:** `list-devices`
- **List installed packages:** `list-apps`
- **Start an application:** `start-app <package_name>`
- **Stop an application:** `stop-app <package_name>`
- **Capture device logs:** `logcat`
- **Take a screenshot:** `screenshot <local_path>`

## Usage

To use the tool, run the `android_tool.py` script with one of the available commands:

```bash
python android_tool.py <command> [options]
```

### Examples

**List connected devices:**

```bash
python android_tool.py list-devices
```

**List installed packages on a specific device:**

```bash
python android_tool.py list-apps --device <device_id>
```

**Start an application:**

```bash
python android_tool.py start-app com.example.app
```

**Stop an application on a specific device:**

```bash
python android_tool.py stop-app com.example.app --device <device_id>
```

**Capture device logs:**

```bash
python android_tool.py logcat
```

**Take a screenshot and save it to `screenshot.png`:**

```bash
python android_tool.py screenshot screenshot.png
```
