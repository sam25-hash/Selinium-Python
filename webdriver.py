
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver = webdriver.Chrome()
# 1. get() - Navigate to URL
driver.get("https://www.google.com")
# 2. get_title() - Get page title
title = driver.title
print(f"Page Title: {title}")
# 3. current_url - Get current URL
current_url = driver.current_url
print(f"Current URL: {current_url}")
# 4. page_source - Get page source
page_source = driver.page_source
print(f"Page Source Length: {len(page_source)}")
# 5. maximize_window() - Maximize browser window
driver.maximize_window()
# 6. set_window_size() - Set window size
driver.set_window_size(1024, 768)
# 7. set_window_position() - Set window position
driver.set_window_position(100, 100)
# 8. back() - Navigate back
driver.back()
# 9. forward() - Navigate forward
driver.forward()
# 10. refresh() - Refresh page
driver.refresh()
# 11. close() - Close current window
driver.close()
# 12. quit() - Close all windows driver.quit()