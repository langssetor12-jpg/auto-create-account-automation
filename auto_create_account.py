#!/usr/bin/env python3
"""
Auto Account Creation Automation Script
========================================
This script demonstrates automated account creation using Selenium WebDriver.
It is intended for educational purposes, testing your own applications, or 
automation tasks where you have explicit permission.

IMPORTANT: 
- Only use this on systems you own or have explicit permission to test.
- Unauthorized automated account creation may violate Terms of Service.
- This script includes a local HTML test form for demonstration.

Requirements:
    pip install selenium webdriver-manager
"""

import time
import random
import string
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


def generate_random_credentials():
    """Generate random user credentials for testing."""
    random_id = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    username = f"user_{random_id}"
    email = f"{username}@testmail.com"
    password = "TestPass123!"  # In real scenarios, generate strong passwords
    return {
        "username": username,
        "email": email,
        "password": password
    }


def setup_driver(headless=True):
    """Configure and return a Chrome WebDriver instance."""
    chrome_options = Options()
    if headless:
        chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    return driver


def create_account(driver, url, credentials):
    """
    Automate the account creation process.
    
    Args:
        driver: Selenium WebDriver instance
        url: The registration page URL
        credentials: Dictionary with username, email, password
    """
    try:
        print(f"Navigating to: {url}")
        driver.get(url)
        
        # Wait for form elements to be present
        wait = WebDriverWait(driver, 10)
        
        # Fill in username
        username_field = wait.until(EC.presence_of_element_located((By.ID, "username")))
        username_field.clear()
        username_field.send_keys(credentials["username"])
        print(f"Entered username: {credentials['username']}")
        
        # Fill in email
        email_field = driver.find_element(By.ID, "email")
        email_field.clear()
        email_field.send_keys(credentials["email"])
        print(f"Entered email: {credentials['email']}")
        
        # Fill in password
        password_field = driver.find_element(By.ID, "password")
        password_field.clear()
        password_field.send_keys(credentials["password"])
        print("Entered password")
        
        # Submit the form
        submit_button = driver.find_element(By.ID, "submitBtn")
        submit_button.click()
        print("Submitted registration form")
        
        # Wait for result message
        time.sleep(2)
        result_div = driver.find_element(By.ID, "result")
        if result_div.text:
            print(f"Server response: {result_div.text}")
        
        return True
        
    except Exception as e:
        print(f"Error during account creation: {str(e)}")
        return False


def main():
    """Main function to run the automation."""
    print("=" * 60)
    print("Account Creation Automation Script")
    print("=" * 60)
    
    # For demonstration, we'll use a local test file
    # In production, replace with your actual target URL
    test_file_path = "file://" + "/workspace/test_form.html"
    
    # Generate random credentials
    credentials = generate_random_credentials()
    print(f"\nGenerated credentials:")
    print(f"  Username: {credentials['username']}")
    print(f"  Email: {credentials['email']}")
    print(f"  Password: {credentials['password']}")
    
    # Setup driver (set headless=False to see the browser)
    driver = None
    try:
        driver = setup_driver(headless=False)  # Set to True for no GUI
        success = create_account(driver, test_file_path, credentials)
        
        if success:
            print("\n✓ Account creation automation completed successfully!")
        else:
            print("\n✗ Account creation failed.")
            
    except Exception as e:
        print(f"\nFatal error: {str(e)}")
    finally:
        if driver:
            print("\nClosing browser...")
            driver.quit()
    
    print("\nScript finished.")


if __name__ == "__main__":
    main()
