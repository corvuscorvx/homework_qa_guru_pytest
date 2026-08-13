import pytest
from selenium import webdriver
from page_github import GitHubPage


def start_browser(width: int, height: int):
    driver = webdriver.Chrome()
    driver.set_window_size(width, height)
    driver.implicitly_wait(5)
    return driver


@pytest.fixture(scope="function", params=["iphone", "android", "desktop", "laptop"])
def window_size(request):
    device = request.param
    if device == "iphone":
        return 430, 932
    if device == "android":
        return 412, 915
    if device == "desktop":
        return 1920, 1080
    if device == "laptop":
        return 1440, 900
    else:
        raise ValueError(f"Ошибка! Передайте правильный параметр, '{device}' не поддерживается")


@pytest.fixture(scope="function")
def desktop_window(window_size):
    width, height = window_size

    if width < 1000:
        pytest.skip(f"Разрешение {width} на {height} не подходит для Web")
    return width, height


@pytest.fixture(scope="function")
def mobile_window(window_size):
    width, height = window_size

    if width >= 1000:
        pytest.skip(f"Разрешение {width} на {height} не подходит для Mobile")
    return width, height


@pytest.fixture(scope="function")
def github_desktop_page(desktop_window):
    width, height = desktop_window
    driver = start_browser(width, height)
    yield GitHubPage(driver)
    driver.quit()


@pytest.fixture(scope="function")
def github_mobile_page(mobile_window):
    width, height = mobile_window
    driver = start_browser(width, height)
    yield GitHubPage(driver)
    driver.quit()
