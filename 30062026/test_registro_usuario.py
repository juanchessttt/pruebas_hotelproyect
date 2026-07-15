from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

def test_registro_usuario_default():
    driver = webdriver.Chrome()

    try:
        driver.get("http://localhost/PROYECTO_HOTEL/")

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT,"Registrarse"))
        ).click()

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID,"nombres"))
        ).send_keys("Ejemplo1")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID,"apellidos"))
        ).send_keys("Llano ejemplo2")

        elemento = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID,"tipoDocumento"))
        )
        select = Select(elemento)
        select.select_by_value("1")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID,"nroDocumento"))
        ).send_keys("098765")

        elemento = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID,"ciudad"))
        )
        select = Select(elemento)
        select.select_by_value("2")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID,"email"))
        ).send_keys("prueba1@gmail.com")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID,"password"))
        ).send_keys("Psw12345678890")

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button"))
        ).click()

        mensaje = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        ).text

        assert "registro exitoso" in mensaje.lower()

        print ("PASS - Registro exitoso")



    finally: 
        driver.quit()


def test_registro_usuario_admin():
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
            EC.element_to_be_clickable((By.LINK_TEXT,"Gestión de Usuarios"))
        ).click()

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT,"Ingresar Nuevo Usuario"))
        ).click()

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID,"nombres"))
        ).send_keys("Ejemplo2")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID,"apellidos"))
        ).send_keys("Llano Ejemplo2")

        elemento = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID,"tipoDocumento"))
        )
        select = Select(elemento)
        select.select_by_value("1")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID,"nroDocumento"))
        ).send_keys("76587657")

        elemento = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID,"ciudad"))
        )
        select = Select(elemento)
        select.select_by_value("2")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID,"email"))
        ).send_keys("prueba2@gmail.com")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID,"contraseña"))
        ).send_keys("Psw234456789")

        elemento = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID,"rol"))
        )
        select = Select(elemento)
        select.select_by_value("Huésped")

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button"))
        ).click()

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "nombre"))
        ).send_keys("Ejemplo1")

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "aplicarfiltro"))
        ).click()

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT,"Editar"))
        ).click()

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT,"Eliminar"))
        ).click()

        WebDriverWait(driver, 10).until(EC.alert_is_present())
        alerta = driver.switch_to.alert

        alerta.accept()


        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "nombre"))
        ).send_keys("Ejemplo2")

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "aplicarfiltro"))
        ).click()

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT,"Editar"))
        ).click()

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT,"Eliminar"))
        ).click()

        WebDriverWait(driver, 10).until(EC.alert_is_present())
        alerta = driver.switch_to.alert

        alerta.accept()

        assert "usuarios_Admin.php" in driver.current_url

        print ("PASS - Registro y eliminacion exitosa desde admin")

    finally: 
        driver.quit()



        



        

