import pytest
from datetime import datetime

@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    path = "reports"
    report_name = "report_" + datetime.now().strftime("%Y-%m-%d_%H-%M-%S") + ".html"
    config.option.htmlpath = f"{path}/{report_name}"

@pytest.fixture(scope="session", autouse=True)
def setup_teardown():
    print("\nSetting up resources...")
    yield
    print("\nTearing down resources...")



