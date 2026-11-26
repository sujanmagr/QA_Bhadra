#drag and drop page automation
#import webdriver
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
#initialize chrome with webdriver
driver=webdriver.Chrome()
#maximize window
driver.maximize_window()
#Navigate to url
url="https://formy-project.herokuapp.com/dragdrop"
driver.get(url)
time.sleep(2)
#Drag and Drop
from selenium.webdriver.common.action_chains import ActionChains
source=driver.find_element(By.XPATH, "//div[@id='image']//img")
destination=driver.find_element(By.XPATH, "//div[@id='box']")
actions=ActionChains(driver)
actions.drag_and_drop(source, destination).perform()
time.sleep(2)
driver.quit()