from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

def test_registro_habitacion():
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

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT,"Gestión de Habitaciones"))
        ).click()

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT,"Ingresar Nueva Habitación"))
        ).click()

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID,"habitacion"))
        ).send_keys("habitacion prueba 4 -1 cama")

        elemento = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID,"estado"))
        )
        select = Select(elemento)
        select.select_by_value("Disponible")

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button"))
        ).click()

        WebDriverWait(driver, 10).until(
            EC.url_contains("habitaciones_Admin.php")
        )

        fila = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//tr[td[contains(text(),'habitacion prueba 4 -1 cama')]]"))
        )
        boton_editar = fila.find_element(By.XPATH, ".//a[text()='Editar']")
        boton_editar.click()

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT,"Eliminar"))
        ).click()

        WebDriverWait(driver, 10).until(EC.alert_is_present())
        alerta = driver.switch_to.alert

        alerta.accept()


        assert "habitaciones_Admin.php" in driver.current_url

        print ("PASS - Registro y eliminacion de habitacion exitoso")

    finally: 
        driver.quit()
