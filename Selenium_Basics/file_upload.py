#Script to upload a file
#import webdriver
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
#initialize chrome with webdriver
driver=webdriver.Chrome()
#maximize window
driver.maximize_window()
#Navigate to url
url="https://formy-project.herokuapp.com/fileupload"
driver.get(url)
time.sleep(2)

file_upload=driver.find_element(By.ID, "file-upload-field")
file_upload.send_keys(r"C:\Users\Bhabisara Budhathoki\Desktop\QA Training\QA_Bhadra\demo.txt")
# file_upload.send_keys("C:/Users/Bhabisara Budhathoki/Desktop/QA Training/QA_Bhadra/demo.txt")
# file_upload.send_keys("C:\\Users\\Bhabisara Budhathoki\\Desktop\\QA Training\\QA_Bhadra\\demo.txt")

time.sleep(2)
driver.quit()
