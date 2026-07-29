from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

def test_nuevo_inventario():
    driver = webdriver.Chrome()

    try: 
        driver.get("http://localhost/PROYECTO_HOTEL_MVC/public/index.php")

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT,"Iniciar Sesión"))
        ).click()

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID,"email"))
        ).send_keys("juanchesst@gmail.com")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "contraseña"))
        ).send_keys("1234567890")

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button"))
        ).click()

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT,"Inventario"))
        ).click()

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT,"Ingresar Nuevo Ítem"))
        ).click()

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID,"nombre"))
        ).send_keys("Ventilador")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "referencia"))
        ).send_keys("001")

        elemento = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID,"estado"))
        )
        select = Select(elemento)
        select.select_by_value("Disponible")

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button"))
        ).click()

        assert "inventarios/listar.php" in driver.current_url

        print ("PASS - Registro de inventario exitoso")

    finally: 
        driver.quit()

def test_actualizar_estado_inventario():
    driver = webdriver.Chrome()

    try:
        driver.get("http://localhost/PROYECTO_HOTEL_MVC/public/index.php")

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT,"Iniciar Sesión"))
        ).click()

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID,"email"))
        ).send_keys("juanchesst@gmail.com")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "contraseña"))
        ).send_keys("1234567890")

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button"))
        ).click()

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT,"Inventario"))
        ).click()

        fila = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//tr[td[text()='Aire Acondicionado']]"))
        )

        select_element = fila.find_element(By.XPATH, ".//select[@id='estado']")
        select = Select(select_element)

        current_value = select_element.get_attribute("value")
        
        if current_value == "Disponible":
            select.select_by_value("Dañado") 
        else:
            select.select_by_value("Disponible") 
        
        
        fila.find_element(By.XPATH, ".//button[contains(text(),'Actualizar')]").click()

        assert "inventarios/listar.php" in driver.current_url

        print("PASS - Estado actualizado correctamente")

    finally:
        driver.quit()
