# Framework de Automação Híbrida: SQL, Data & UI Testing 🚀

Este projeto é um ecossistema completo de automação de testes que integra a validação de banco de dados (MySQL), auditoria de dados (Pandas) e automação de interface (Selenium). O objetivo é garantir a integridade dos dados desde o backend até a experiência final do usuário.

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python 3.13+
* **Automação Web:** Selenium WebDriver
* **Banco de Dados:** MySQL (via mysql-connector & SQLAlchemy)
* **Análise de Dados:** Pandas (Auditoria de estoque e integridade)
* **Motor de Testes:** Pytest com execução paralela (pytest-xdist)
* **Relatórios:** Pytest-HTML com evidências embutidas

## 🏗️ Arquitetura do Projeto

O projeto utiliza o padrão **Page Object Model (POM)** para garantir a manutenibilidade e escalabilidade do código.

* `pages/`: Encapsulamento dos elementos da interface web.
* `tests/`: Scripts de teste funcional e de segurança.
* `database_helper.py`: Camada de abstração para conexão e queries SQL.
* `conftest.py`: Configurações globais e captura automática de screenshots.

## 🌟 Funcionalidades Principais

1.  **Auditoria de Dados:** O script utiliza Pandas para verificar anomalias no banco de dados (ex: estoque baixo) antes de iniciar os testes de interface.
2.  **Massa de Dados Dinâmica:** Os usuários de teste são recuperados diretamente do MySQL, permitindo testar múltiplos perfis sem alterar o código.
3.  **Execução em Paralelo:** Capaz de abrir múltiplos navegadores simultaneamente para reduzir o tempo de execução.
4.  **Security Testing:** Inclusão de testes de vulnerabilidade como **SQL Injection** para validar a segurança dos campos de entrada.
5.  **Relatório Auditável:** Geração de um arquivo HTML único contendo os resultados e screenshots de cada etapa.

## 🚀 Como Executar

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/seu-usuario/seu-repositorio.git](https://github.com/seu-usuario/seu-repositorio.git)
    ```

2.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure o Banco de Dados:**
    Ajuste as credenciais no arquivo `database_helper.py` para apontar para sua instância local do MySQL.

4.  **Rode os testes via Terminal ou Arquivo .BAT:**
    Clique duas vezes em `executar_testes.bat` ou use o comando:
    ```bash
    python -m pytest main.py -n 3 --html=relatorio_final.html --self-contained-html
    ```
5. **Estrutura do Projeto**

Automacao-de-Dados/
├── assets/               # Screenshots automáticas das execuções (Evidências)
├── img/                  # Imagens de suporte para a documentação
├── pages/
│   └── login_page.py     # Elementos e ações da página (Page Object Model)
├── tests/
│   └── test_seguranca.py # Testes de vulnerabilidade (SQL Injection)
├── config.py             # Parâmetros de conexão e ambiente
├── conftest.py           # Configurações do Pytest e captura de logs/fotos
├── database_helper.py    # Funções de integração com MySQL
├── executar_automacao.bat# Script de execução rápida para Windows
├── main.py               # Fluxos principais de teste funcional
├── README.md             # Documentação do projeto
└── requirements.txt      # Gerenciamento de dependências

---

## 📸 Evidências de Execução

Abaixo, um exemplo do relatório gerado automaticamente, destacando a captura de logs de segurança e screenshots embutidos:

![Relatório de Testes](img/Teste%20de%20validacao.png)

---
Desenvolvido como projeto de portfólio para automação de testes ponta a ponta.