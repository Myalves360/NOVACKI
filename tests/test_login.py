import time
from pages.login_page import LoginPage

def test_login_sucesso(driver):
    login = LoginPage(driver)
    login.abrir()
    login.fazer_login("rep.cleber", "novacki")

    # Espera para carregar a próxima página (substituir por WebDriverWait futuramente)
    time.sleep(3)

    # Verificação simples - se a URL mudou ou se existe um elemento esperado
    assert "dashboard" in driver.current_url.lower() or "home" in driver.current_url.lower()
