# pages/login_page.py
from selenium.webdriver.common.by import By

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        # Aqui centralizamos todos os "endereços" (locators) do site
        self.campo_usuario = (By.ID, "user-name")
        self.campo_senha = (By.ID, "password")
        self.botao_login = (By.ID, "login-button")
        self.titulo_produtos = (By.CLASS_NAME, "title")

    def realizar_login(self, usuario, senha):
        self.driver.find_element(*self.campo_usuario).send_keys(usuario)
        self.driver.find_element(*self.campo_senha).send_keys(senha)
        self.driver.find_element(*self.botao_login).click()

    def obter_titulo_pagina(self):
        return self.driver.find_element(*self.titulo_produtos).text