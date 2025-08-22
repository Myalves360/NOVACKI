from selenium.webdriver.common.by import By

class LoginNegativoPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "http://10.15.1.213/login"

        # Localizadores
        self.username_input = (By.ID, "user")
        self.password_input = (By.ID, "password")
        self.login_button = (By.XPATH, "//button[contains(text(), 'Entrar')]")  # ajuste se necessário

    def abrir(self):
        self.driver.get(self.url)

    def fazer_login_invalido(self, usuario, senha):
        self.driver.find_element(*self.username_input).send_keys(usuario)
        self.driver.find_element(*self.password_input).send_keys(senha)
        self.driver.find_element(*self.login_button).click()

    # Métodos para pegar o valor atual dos campos
    def get_username(self):
        return self.driver.find_element(*self.username_input).get_attribute("value")

    def get_password(self):
        return self.driver.find_element(*self.password_input).get_attribute("value")