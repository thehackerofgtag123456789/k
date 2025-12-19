# YouTube Subscription Bot

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

def subscribe_to_channel(channel_url, num_subscriptions):
    # Set up the WebDriver for Mac
    options = webdriver.ChromeOptions()
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    driver = webdriver.Chrome(options=options)

    # Open YouTube channel
    driver.get(channel_url)
    time.sleep(5)  # Wait for the page to load

    for _ in range(num_subscriptions):
        try:
            # Click the subscribe button
            subscribe_button = driver.find_element(By.XPATH, '//*[@id="subscribe-button"]/ytd-subscribe-button-renderer')
            subscribe_button.click()
            time.sleep(2)  # Wait for the subscription to process
        except Exception as e:
            print(f"An error occurred: {e}")
            break

    driver.quit()

# Usage
channel_url = "https://www.youtube.com/channel/TTSD3XXY"
num_subscriptions = 10  # Set the number of subscriptions you want
subscribe_to_channel(channel_url, num_subscriptions)
