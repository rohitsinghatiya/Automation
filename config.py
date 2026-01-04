# Chrome Configuration
# Replace the path below with your actual Chrome User Data Directory path.
# On Windows, it is typically: C:\Users\<YourUsername>\AppData\Local\Google\Chrome\User Data
# On macOS, it is typically: /Users/<YourUsername>/Library/Application Support/Google/Chrome
# On Linux, it is typically: /home/<YourUsername>/.config/google-chrome

import os
import platform

def get_default_user_data_dir():
    system = platform.system()
    if system == "Windows":
        return os.path.join(os.environ["LOCALAPPDATA"], "Google", "Chrome", "User Data")
    elif system == "Darwin":
        return os.path.join(os.path.expanduser("~"), "Library", "Application Support", "Google", "Chrome")
    elif system == "Linux":
        return os.path.join(os.path.expanduser("~"), ".config", "google-chrome")
    return ""

# You can manually set this path if the automatic detection doesn't work or if you want to use a specific profile.
CHROME_USER_DATA_DIR = r"C:\Users\YourUsername\AppData\Local\Google\Chrome\User Data"

# The profile directory name. Usually "Default" or "Profile 1", "Profile 2", etc.
CHROME_PROFILE_DIR = "Default"
