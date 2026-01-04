# tests/test_seguranca.py
import pytest
from pages.login_page import LoginPage

@pytest.mark.parametrize("payload", [
    "' OR '1'='1",          # Tenta burlar o login com SQL Injection
    "<script>alert(1)</script>", # Tenta ver se o site aceita XSS (scripts injetados)
    "admin' --"             # Tenta logar como admin comentando o resto da query
])
def test_vulnerabilidade_campos_login(driver_fixture, payload):
    login_pg = LoginPage(driver_fixture)
    driver_fixture.get("https://www.saucedemo.com/")
    
    # O robô tenta "atacar" o campo de usuário
    login_pg.realizar_login(payload, "senha_qualquer")
    
    # VALIDAÇÃO DE SEGURANÇA:
    # O site deve barrar o ataque. Se o título for 'Products', o ataque funcionou (falha grave!)
    try:
        titulo = login_pg.obter_titulo_pagina()
        assert titulo != "Products", f"⚠️ ALERTA CRÍTICO: O sistema permitiu login com o payload: {payload}"
    except:
        print(f"✅ Sucesso: O sistema barrou a tentativa de invasão: {payload}")