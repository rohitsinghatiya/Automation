import time
import os
import sys
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import config

def setup_driver():
    """Initializes the Chrome WebDriver with the specified options."""
    chrome_options = Options()

    # Path to the User Data Directory to use existing profile (login/cookies)
    user_data_dir = config.CHROME_USER_DATA_DIR
    if "YourUsername" in user_data_dir:
        print("WARNING: It looks like you haven't updated the CHROME_USER_DATA_DIR in config.py.")
        print("Please update it to your actual Chrome User Data path.")
        # Attempting to use default detection if user didn't change it
        detected_path = config.get_default_user_data_dir()
        if detected_path and os.path.exists(detected_path):
             print(f"Attempting to use detected path: {detected_path}")
             user_data_dir = detected_path
        else:
             print("Could not detect default path. Please update config.py.")

    chrome_options.add_argument(f"--user-data-dir={user_data_dir}")
    chrome_options.add_argument(f"--profile-directory={config.CHROME_PROFILE_DIR}")

    # Keep the browser open after script finishes (optional, but requested in prompt as 'detach')
    chrome_options.add_experimental_option("detach", True)

    # Disable automation flags to reduce detection
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option("useAutomationExtension", False)

    # Initialize the driver
    try:
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        return driver
    except Exception as e:
        print(f"Error initializing Chrome Driver: {e}")
        print("Make sure Chrome is closed before running this script if you are using the same profile.")
        sys.exit(1)

def wait_for_response_completion(driver, timeout=120):
    """
    Waits for the response to be fully generated.
    This logic checks for the send button to reappear or be enabled,
    indicating that generation has stopped.
    """
    print("Waiting for response generation to complete...")
    try:
        # The send button usually has a specific data-testid.
        # When generating, it might change to a stop button or be disabled.
        # We wait for the send button to be present and clickable again.

        # Adjust selector based on current ChatGPT DOM.
        # data-testid="send-button" is common.
        WebDriverWait(driver, timeout).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-testid="send-button"]'))
        )
        # Give a small buffer time for UI to settle
        time.sleep(2)
        print("Response generation complete.")
    except Exception as e:
        print(f"Timeout waiting for response: {e}")

def get_last_response(driver):
    """Extracts the text from the last assistant message."""
    try:
        # Assistant messages usually have data-message-author-role="assistant"
        messages = driver.find_elements(By.CSS_SELECTOR, '[data-message-author-role="assistant"]')
        if messages:
            last_message = messages[-1]
            # Extract text. Sometimes the text is inside a specific child div like .markdown
            return last_message.text
        else:
            print("No assistant messages found.")
            return None
    except Exception as e:
        print(f"Error extracting response: {e}")
        return None

def main():
    driver = setup_driver()

    try:
        print("Navigating to ChatGPT...")
        driver.get("https://chatgpt.com")

        # Manual verification step
        input("Press Enter after the page loads and you are verified (logged in/CAPTCHA solved)...")

        # User prompt
        user_prompt = "Hello, tell me a fun fact about space."
        print(f"Sending prompt: {user_prompt}")

        # Locate the text area
        # Try multiple robust selectors
        try:
            textarea = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.ID, "prompt-textarea"))
            )
        except:
             # Fallback
             textarea = driver.find_element(By.TAG_NAME, "textarea")

        # Clear and send keys.
        # Sometimes clear() doesn't work well with React apps, so we might need to send keys directly.
        textarea.click()

        # Robust way to clear input (Ctrl+A, Backspace) to avoid React state issues with clear()
        # Use COMMAND for macOS, CONTROL for Windows/Linux
        import platform
        cmd_ctrl = Keys.COMMAND if platform.system() == "Darwin" else Keys.CONTROL

        textarea.send_keys(cmd_ctrl, "a")
        textarea.send_keys(Keys.BACKSPACE)

        textarea.send_keys(user_prompt)
        textarea.send_keys(Keys.ENTER)

        # Wait for generation to finish
        # We wait for the 'send' button to act as 'stop generating' then back to 'send'
        # Or simpler: wait until the send button is clickable again.
        # Note: When we press enter, the send button turns into a stop button (or similar).
        # We need to wait for it to become the send button again.

        # Short sleep to allow the UI to switch to "generating" state
        time.sleep(2)

        wait_for_response_completion(driver)

        # Extract response
        response_text = get_last_response(driver)

        if response_text:
            print("Response extracted successfully.")
            print("-" * 20)
            print(response_text)
            print("-" * 20)

            # Save to file
            with open("response.txt", "w", encoding="utf-8") as f:
                f.write(response_text)
            print("Response saved to response.txt")
        else:
            print("Failed to extract response.")

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        # Since 'detach' is True, the browser will stay open.
        # If we wanted to close it, we would call driver.quit()
        print("Script finished. Browser remains open due to 'detach' option.")

if __name__ == "__main__":
    main()
