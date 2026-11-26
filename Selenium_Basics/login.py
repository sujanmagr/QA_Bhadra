#Saucedemo Login page automation
#import webdriver
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

#initialize chrome with webdriver
driver=webdriver.Chrome()
#maximize window
driver.maximize_window()
#Navigate to url
url="https://www.saucedemo.com/"
driver.get(url)
time.sleep(2)
'''
ID Locators
username=user-name
password=password
login_button=login-button

XPATH Locators
username=
Relative XPATH
//*[@id="user-name"]
Absolute XPATH
/html/body/div[1]/div/div[2]/div[1]/div/div/form/div[1]/input
password=
Relative XPATH
//*[@id="password"]
Absolute XPATH
/html/body/div[1]/div/div[2]/div[1]/div/div/form/div[2]/input
login_button=
//*[@id="login-button"]
'''
#Locators
# username=driver.find_element(By.ID, "user-name")
username=driver.find_element(By.XPATH, "//*[@id='user-name']")
password=driver.find_element(By.ID, "password")
login_button=driver.find_element(By.ID, "login-button")

#Actions
username.send_keys("standard_user")
time.sleep(2)
password.send_keys("secret_sauce")
time.sleep(1)
#actions chains or mouse actions
from selenium.webdriver.common.action_chains import ActionChains
action=ActionChains(driver)
# action.move_to_element(login_button).perform()

# login_button.click()
time.sleep(2)

# assert "inventory" in driver.current_url, "Login failed!"
#DropDown
# from selenium.webdriver.support.ui import Select
# dropdown_menu=driver.find_element(By.XPATH, "//select[@aria-label='Sort products']")
# select=Select(dropdown_menu)
# select.select_by_value("hilo")
# time.sleep(2)
driver.quit()