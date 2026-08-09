import os
import winreg


def get_executable_paths():
    registry_paths = [
        (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall"),
        (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Wow6432Node\Microsoft\Windows\CurrentVersion\Uninstall"),
        (winreg.HKEY_CURRENT_USER, r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall")
    ]

    program_dict = {}

    for hive, path in registry_paths:
        try:
            with winreg.OpenKey(hive, path) as key:
                for i in range(winreg.QueryInfoKey(key)[0]):
                    try:
                        subkey_name = winreg.EnumKey(key, i)
                        with winreg.OpenKey(key, subkey_name) as subkey:
                            # 1. Get the friendly display name
                            app_name, _ = winreg.QueryValueEx(subkey, "DisplayName")

                            # 2. Try to get the specific launch string if it exists
                            try:
                                launch_string, _ = winreg.QueryValueEx(subkey, "DisplayIcon")
                                # Clean up the icon path (remove icon index numbers like ',0')
                                exe_path = launch_string.split(',')[0].strip('"')
                                if exe_path.lower().endswith('.exe') and os.path.exists(exe_path):
                                    program_dict[app_name] = exe_path
                                    continue
                            except FileNotFoundError:
                                pass

                            # 3. Fallback: Check the installation folder for .exe files
                            try:
                                install_location, _ = winreg.QueryValueEx(subkey, "InstallLocation")
                                install_location = install_location.strip('"')

                                if os.path.isdir(install_location):
                                    # Look for .exe files in the root of the install folder
                                    files = os.listdir(install_location)
                                    exes = [f for f in files if f.lower().endswith('.exe')]

                                    if exes:
                                        # Pick the first .exe or one matching the app name
                                        chosen_exe = exes[0]
                                        for exe in exes:
                                            if app_name.lower() in exe.lower():
                                                chosen_exe = exe
                                                break
                                        program_dict[app_name] = os.path.join(install_location, chosen_exe)
                            except (FileNotFoundError, OSError):
                                pass

                    except FileNotFoundError:
                        continue
        except OSError:
            continue

    return program_dict

