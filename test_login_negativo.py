import pytest
from pages.login_negativo_page import LoginNegativoPage

def test_login_negativo(driver):
    login_page = LoginNegativoPage(driver)
    login_page.abrir()

    # Login inválido
    login_page.fazer_login_invalido("usuario_invalido", "senha_errada")

    # Verifica se os campos foram limpos
    assert login_page.get_username() == ""
    assert login_page.get_password() == ""

    # Fecha o navegador
    driver.quit()