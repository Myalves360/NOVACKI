import pytest
from pages.login_page import LoginPage
from pages.gerencia_usuarios_page import GerenciaUsuariosPage
from selenium import webdriver

@pytest.fixture(scope="module")
def driver():
    # Inicializa o driver do navegador (neste caso, Chrome)
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    # Fecha o navegador após a conclusão de todos os testes no módulo
    driver.quit()

def test_navegacao_para_gerenciamento_de_usuarios(driver):
    """
    Testa se é possível navegar da página de login até a página
    de Gerenciamento de Usuários.
    """
    # 1. Instancia a página de login
    login_page = LoginPage(driver)
    login_page.abrir()

    # 2. Faz o login com credenciais válidas
    login_page.fazer_login("rep.cleber", "novacki") # Substitua "senha123" pela senha correta

    # 3. Instancia a página de gerenciamento de usuários e navega para ela
    gerencia_usuarios_page = GerenciaUsuariosPage(driver)
    gerencia_usuarios_page.navegar_para_gerenciamento_usuarios()

    # 4. Verificação (Assertion)
    # Verifica se a URL atual mudou para a URL da página de gerenciamento de usuários
    # Isso é uma forma de garantir que a navegação ocorreu com sucesso.
    # Outra opção seria verificar se um elemento específico da página está visível.
    assert driver.current_url == gerencia_usuarios_page.url, "Falha na navegação para a página de Gerenciamento de Usuários."