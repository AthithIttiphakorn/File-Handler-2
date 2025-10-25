import os
import winshell

def add_to_startup(target_path):
    """
    Create a shortcut to watcher.exe in the Windows Startup folder.
    This ensures the download watcher starts automatically when Windows boots.
    
    Args:
        target_path (str): Full path to the watcher.exe file
    """
    # Get Windows Startup folder path
    startup_dir = os.path.join(
        os.getenv('APPDATA'),
        r'Microsoft\Windows\Start Menu\Programs\Startup'
    )
    
    # Define path for the new shortcut
    shortcut_path = os.path.join(startup_dir, "DownloadWatcher.lnk")

    # Create and configure the shortcut
    with winshell.shortcut(shortcut_path) as shortcut:
        shortcut.path = target_path
        shortcut.description = "Download Watcher Background Service"
        shortcut.working_directory = os.path.dirname(target_path)
        shortcut.icon_location = (target_path, 0)

    print(f"✅ Added to startup: {shortcut_path}")

if __name__ == "__main__":
    # Get the full path to watcher.exe in the current directory
    exe_path = os.path.join(os.getcwd(), "watcher.exe")
    add_to_startup(exe_path)