from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def inicio_session_correcto():
    drive = webdriver.Chrome()
    try:
        drive.get("https://the-internet.herokuapp.com/")
        time.sleep(2)
        drive.find_element(By.LINK_TEXT,"Form Authentication").click()
        time.sleep(3)
        drive.find_element(By.ID, "username").send_keys("tomsmith")
        time.sleep(2)
        drive.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
        time.sleep(2)
        drive.find_element(By.CSS_SELECTOR, "button").click()
        time.sleep(3)
        mensaje = drive.find_element(By.ID, "flash").text

        if "you logged into a secure area!" in mensaje.lower():
            print ("PASS . Test inicio de sesion correcto")
        else:
            print("FAIL - Test inicio de sesion")


    finally: 
        drive.quit()

inicio_session_correcto()
