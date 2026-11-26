#Saucedemo Login page automation
#import webdriver
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
#initialize chrome with webdriver
driver=webdriver.Chrome()
#maximize window
driver.maximize_window()
#Navigate to url
url="https://sagar-test-qa.vercel.app/"
driver.get(url)
# driver.implicitly_wait(20)
# time.sleep(2)
#Locators
#Explicitly wait
wait=WebDriverWait(driver, 10)
username=driver.find_element(By.ID, "username")
# username=driver.find_element(By.XPATH, "//*[@id='user-name']")
# password=driver.find_element(By.ID, "password")
password=wait.until(EC.visibility_of_element_located((By.ID, "password")))

# login_button=driver.find_element(By.ID, "login-button")
login_button=wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']")))

#Actions
username.send_keys("standard_user")
# time.sleep(2)
password.send_keys("secret_sauce")
# time.sleep(1)
login_button.click()
time.sleep(3)
alert=driver.switch_to.alert
# alert.accept()
alert.dismiss()
time.sleep(2)
driver.quit()

