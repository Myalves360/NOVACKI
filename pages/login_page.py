from selenium.webdriver.common.by import By

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "http://10.15.1.213/login"

        # Localizadores
        self.username_input = (By.ID, "user")
        self.password_input = (By.ID, "password")
        self.login_button = (By.XPATH, "//button[contains(text(), 'Entrar')]")

    def abrir(self):
        self.driver.get(self.url)

    def preencher_usuario(self, usuario):
        self.driver.find_element(*self.username_input).send_keys(usuario)

    def preencher_senha(self, senha):
        self.driver.find_element(*self.password_input).send_keys(senha)

    def clicar_login(self):
        self.driver.find_element(*self.login_button).click()

    def fazer_login(self, usuario, senha):
        self.preencher_usuario(usuario)
        self.preencher_senha(senha)
        self.clicar_login()

