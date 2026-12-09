import subprocess
import argparse

def run_adb_command(command, text=True):
    """Runs an adb command and returns its output."""
    try:
        result = subprocess.run(
            ["adb"] + command,
            capture_output=True,
            text=text,
            check=True
        )
        return result.stdout.strip() if text else result.stdout
    except FileNotFoundError:
        return "Error: 'adb' command not found. Please install the Android SDK Platform-Tools and ensure 'adb' is in your system's PATH."
    except subprocess.CalledProcessError as e:
        return f"Error: {e.stderr.strip() if text else e.stderr}"


def list_devices():
    """Returns a list of connected devices."""
    return run_adb_command(["devices"])


def list_apps(device_id=None):
    """Returns a list of installed packages on a device."""
    command = []
    if device_id:
        command.extend(["-s", device_id])
    command.extend(["shell", "pm", "list", "packages"])
    return run_adb_command(command)


def start_app(package_name, device_id=None):
    """Starts an application on a device."""
    command = []
    if device_id:
        command.extend(["-s", device_id])
    command.extend(["shell", "monkey", "-p", package_name, "-c", "android.intent.category.LAUNCHER", "1"])
    return run_adb_command(command)


def stop_app(package_name, device_id=None):
    """Stops an application on a device."""
    command = []
    if device_id:
        command.extend(["-s", device_id])
    command.extend(["shell", "am", "force-stop", package_name])
    return run_adb_command(command)


def logcat(device_id=None):
    """Captures and displays device logs."""
    command = []
    if device_id:
        command.extend(["-s", device_id])
    command.extend(["logcat", "-d"])
    return run_adb_command(command)


def screenshot(local_path, device_id=None):
    """Takes a screenshot of the device's screen and saves it to a local file."""
    command = []
    if device_id:
        command.extend(["-s", device_id])
    command.extend(["exec-out", "screencap", "-p"])

    image_data = run_adb_command(command, text=False)
    if isinstance(image_data, bytes):
        try:
            with open(local_path, "wb") as f:
                f.write(image_data)
            return f"Screenshot saved to {local_path}"
        except IOError as e:
            return f"Error saving screenshot: {e}"
    else:
        return image_data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Android Developer Tool")
    subparsers = parser.add_subparsers(dest="command")

    # List devices
    parser_list_devices = subparsers.add_parser("list-devices", help="List connected devices")

    # List apps
    parser_list_apps = subparsers.add_parser("list-apps", help="List installed packages on a device")
    parser_list_apps.add_argument("--device", help="Device ID")

    # Start app
    parser_start_app = subparsers.add_parser("start-app", help="Start an application on a device")
    parser_start_app.add_argument("package_name", help="Package name of the app to start")
    parser_start_app.add_argument("--device", help="Device ID")

    # Stop app
    parser_stop_app = subparsers.add_parser("stop-app", help="Stop an application on a device")
    parser_stop_app.add_argument("package_name", help="Package name of the app to stop")
    parser_stop_app.add_argument("--device", help="Device ID")

    # Logcat
    parser_logcat = subparsers.add_parser("logcat", help="Capture and display device logs")
    parser_logcat.add_argument("--device", help="Device ID")

    # Screenshot
    parser_screenshot = subparsers.add_parser("screenshot", help="Take a screenshot of the device's screen")
    parser_screenshot.add_argument("local_path", help="Local path to save the screenshot")
    parser_screenshot.add_argument("--device", help="Device ID")

    args = parser.parse_args()

    if args.command == "list-devices":
        print(list_devices())
    elif args.command == "list-apps":
        print(list_apps(args.device))
    elif args.command == "start-app":
        print(start_app(args.package_name, args.device))
    elif args.command == "stop-app":
        print(stop_app(args.package_name, args.device))
    elif args.command == "logcat":
        print(logcat(args.device))
    elif args.command == "screenshot":
        print(screenshot(args.local_path, args.device))
