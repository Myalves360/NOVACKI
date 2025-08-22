from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class GerenciaUsuariosPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "http://10.15.1.213/user-management"  # Altere para a URL correta se necessário

        # Localizadores
        self.menu_cadastro = (By.XPATH, "//div[contains(text(), 'Cadastros')]")
        self.submenu_gerencia_usuarios = (By.XPATH, "//div[contains(text(), 'Gerenciamento de Usuários')]")

    def navegar_para_gerenciamento_usuarios(self):
        """
        Navega para a página de Gerenciamento de Usuários clicando
        no menu 'Cadastros' e depois no submenu 'Gerenciamento de Usuários'.
        """
        # Espera o menu 'Cadastros' estar visível e clica nele
        wait = WebDriverWait(self.driver, 10)
        menu_cadastro_element = wait.until(EC.visibility_of_element_located(self.menu_cadastro))
        menu_cadastro_element.click()
        
        # Espera o submenu 'Gerenciamento de Usuários' estar visível e clica nele
        submenu_gerencia_usuarios_element = wait.until(EC.visibility_of_element_located(self.submenu_gerencia_usuarios))
        submenu_gerencia_usuarios_element.click()