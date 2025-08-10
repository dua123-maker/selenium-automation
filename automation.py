from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver = webdriver.Chrome()
driver.get("https://online.umt.edu.pk/")
username = driver.find_element(By.ID,"student_id")
password = driver.find_element(By.NAME,"password")
captcha_field = driver.find_element(By.XPATH,'//*[@id="SecurityCode"]')
security_code = driver.find_element(By.CLASS_NAME,"captcha")
login_btn = driver.find_element(By.ID,"loginbtn")

username.send_keys("fhdjgbhjd")
password.send_keys("hgfjfdgnjfd")
captcha_field.send_keys(security_code.text)
login_btn.click()

time.sleep(20)