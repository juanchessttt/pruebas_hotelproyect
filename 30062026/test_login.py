from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



def test_inicio_session_correcto_admin():
    driver = webdriver.Chrome()
    
    try:
        driver.get("http://localhost/PROYECTO_HOTEL/")
        
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT,"Iniciar Sesion"))
        ).click()
        
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID,"email"))
        ).send_keys("juanchesst@gmail.com")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "contraseña"))
        ).send_keys("12345")

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button"))
        ).click()

        mensaje = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "h1"))
        ).text

        assert "bienvenido administrador" in mensaje.lower()

        print ("PASS - Login Admin Correcto")


    finally: 
        driver.quit()


def test_inicio_session_correcto_recep():
    driver = webdriver.Chrome()
    
    try:
        driver.get("http://localhost/PROYECTO_HOTEL/")
        
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT,"Iniciar Sesion"))
        ).click()
        
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID,"email"))
        ).send_keys("miguel@gmail.com")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "contraseña"))
        ).send_keys("12345")

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button"))
        ).click()

        mensaje = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "h1"))
        ).text

        assert "bienvenido recepcionista!" in mensaje.lower()

        print ("PASS - Login Recepcionista Correcto")


    finally: 
        driver.quit()

def test_inicio_session_correcto_huesped():
    driver = webdriver.Chrome()
    
    try:
        driver.get("http://localhost/PROYECTO_HOTEL/")
        
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT,"Iniciar Sesion"))
        ).click()
        
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID,"email"))
        ).send_keys("milton123@gmail.com")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "contraseña"))
        ).send_keys("12345")

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button"))
        ).click()

        mensaje = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "h1"))
        ).text

        assert "bienvenido!" in mensaje.lower()

        print ("PASS - Login Huesped Correcto")


    finally: 
        driver.quit()


