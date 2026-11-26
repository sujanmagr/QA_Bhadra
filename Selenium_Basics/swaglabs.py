#Saucedemo Login page automation
#import webdriver
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
#initialize chrome with webdriver
driver=webdriver.Chrome()
#maximize window
driver.maximize_window()
#Navigate to url
url="https://www.saucedemo.com/"
driver.get(url)
driver.implicitly_wait(20)
# time.sleep(2)
#Locators
#Explicitly wait
wait=WebDriverWait(driver, 10)
# username=driver.find_element(By.ID, "user-name")
username=driver.find_element(By.XPATH, "//*[@id='user-name']")
# password=driver.find_element(By.ID, "password")
password=wait.until(EC.visibility_of_element_located((By.ID, "password")))

# login_button=driver.find_element(By.ID, "login-button")
login_button=wait.until(EC.element_to_be_clickable((By.ID, "login-button")))

#Actions
username.send_keys("standard_user")
# time.sleep(2)
password.send_keys("secret_sauce")
# time.sleep(1)
# actions=ActionChains(driver)
# actions.send_keys(Keys.ENTER).perform()
login_button.screenshot("Login_button.png")
login_button.click()
time.sleep(2)
driver.save_screenshot("login.png")

# login_button.send_keys(Keys.CONTROL+Keys.SHIFT)
# time.sleep(2)
# if "inventory" in driver.currnt_url:
#     print("Login Successful!")

# else:
#     print("Login Unsuccessful")

# assert "inventory" in driver.current_url, "Login failed!"
# assert "https://www.saucedemo.com/inventory.html" in driver.current_url
driver.quit()

