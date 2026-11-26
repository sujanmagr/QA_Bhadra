#import webdriver
from selenium import webdriver
import time
#initialize chrome with webdriver
driver=webdriver.Edge()
time.sleep(1)
#maximize window
driver.maximize_window()
#Navigate to url
url="https://www.google.com/"
driver.get(url)
time.sleep(2)
#check current url
print("The current url is :",driver.current_url)
print("The page title is ", driver.title)
driver.get("https://www.saucedemo.com/")
time.sleep(1)
print("The current url is:", driver.current_url)
print("The page title is ", driver.title)
#refresh the window/browser
driver.refresh()
time.sleep(1)
#Browser back navigation
driver.back()
time.sleep(1)
#Browser forward navigation
driver.forward()
time.sleep(1)
#Quit driver
driver.quit()


