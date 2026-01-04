# conftest.py
import pytest

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extra', [])

    # Dentro do conftest.py
    if report.when == 'call':
        driver = item.funcargs.get('driver_fixture')
        if driver:
            # Captura para embutir no HTML
            screenshot = driver.get_screenshot_as_base64()
            extra.append(pytest_html.extras.image(screenshot, 'Screenshot'))
            
            # Opcional: Salvar uma cópia física na pasta assets
            nome_arquivo = f"assets/{item.name}.png"
            driver.save_screenshot(nome_arquivo)