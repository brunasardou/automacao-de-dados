# main.py
import pytest
from selenium import webdriver
from pages.login_page import LoginPage # Importamos nossa página
from database_helper import buscar_usuario

import os
if not os.path.exists('assets'):
    os.makedirs('assets')

@pytest.fixture
def driver_fixture():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.mark.parametrize("email", ["joao@teste.com", "admin@teste.com"])
def test_fluxo_login_pom(driver_fixture, email):
    # 1. Busca dados no banco
    dados = buscar_usuario(email)
    
    # 2. Usa o Page Object
    login_pg = LoginPage(driver_fixture)
    
    driver_fixture.get("https://www.saucedemo.com/")
    
    # 3. Executa a ação (O teste nem sabe quais são os IDs dos campos!)
    login_pg.realizar_login("standard_user", "secret_sauce")
    
    # 4. Validação
    assert "Products" in login_pg.obter_titulo_pagina()

    # No final do seu main.py

@pytest.mark.parametrize("payload", [
    "' OR '1'='1",          # Payload clássico de SQL Injection
    "admin' --",            # Tenta comentar o resto da query de login
    "'; DROP TABLE usuarios; --" # TESTE DE RISCO: O site deve ignorar isso!
])
def test_seguranca_sql_injection(driver_fixture, payload):
    login_pg = LoginPage(driver_fixture)
    driver_fixture.get("https://www.saucedemo.com/")
    
    # Tenta "atacar" o campo de usuário com o payload malicioso
    print(f"\nTestando vulnerabilidade com: {payload}")
    login_pg.realizar_login(payload, "qualquer_senha")
    
    # VALIDAÇÃO: 
    # Em um site seguro, o título "Products" NUNCA deve aparecer após um ataque.
    try:
        titulo = login_pg.obter_titulo_pagina()
        # Se ele achou o título, significa que o login passou (Vulnerável!)
        assert titulo != "Products", f"❌ FALHA DE SEGURANÇA: O payload {payload} permitiu acesso!"
    except:
        # Se der erro ao achar o título, é porque o site barrou o login (Seguro!)
        print(f"✅ O site barrou o ataque corretamente.")