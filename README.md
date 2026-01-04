# ChatGPT Local Automation Tool (No-API)

This project automates interactions with the ChatGPT web interface using Selenium and your existing Chrome profile. This allows you to bypass login and CAPTCHA by using your active session.

## Prerequisites

1.  **Python 3.x**: Ensure you have Python installed.
2.  **Google Chrome**: You need the Google Chrome browser installed.
3.  **Chrome Profile**: You should be logged into ChatGPT on your Chrome browser.

## Installation

1.  Clone this repository or download the files.
2.  Install the required Python packages:

    ```bash
    pip install selenium webdriver-manager
    ```

## Configuration

You need to configure the script to point to your Chrome User Data Directory.

1.  Open `config.py`.
2.  Update the `CHROME_USER_DATA_DIR` variable.

### How to find your Chrome User Data Directory

**Windows:**
1.  Press `Win + R`, type `%LOCALAPPDATA%\Google\Chrome\User Data`, and press Enter.
2.  Copy the path from the address bar.
3.  It usually looks like: `C:\Users\<YourUsername>\AppData\Local\Google\Chrome\User Data`

**macOS:**
1.  Open Finder.
2.  Go to `~/Library/Application Support/Google/Chrome`.
3.  Copy the path.

**Linux:**
1.  Go to `~/.config/google-chrome`.

**Important:** You must close all open Chrome windows before running this script, as Selenium needs exclusive access to the profile directory (unless you copy the profile to a new location, but closing Chrome is the easiest way).

## Usage

1.  Run the script:

    ```bash
    python main.py
    ```

2.  The script will open a new Chrome window using your profile.
3.  It will navigate to `https://chatgpt.com`.
4.  If prompted, perform any manual verification (login or CAPTCHA).
5.  Press **Enter** in the terminal console when you are ready.
6.  The script will send a prompt ("Hello, tell me a fun fact about space."), wait for the response, and save it to `response.txt`.

## Troubleshooting

-   **Chrome crashes immediately**: Make sure you have closed all other Chrome instances.
-   **"DevToolsActivePort file doesn't exist"**: This usually means Chrome failed to start, often because the profile is in use.
-   **Selectors not working**: ChatGPT updates their UI frequently. If the script fails to find the input box or response, the CSS selectors in `main.py` might need updating.
