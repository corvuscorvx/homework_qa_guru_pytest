import pytest


@pytest.mark.parametrize("window_size", ["desktop", "laptop", "iphone", "android"], indirect=True)
def test_sing_in_desktop(github_desktop_page, window_size):
    github_desktop_page.open()
    github_desktop_page.click_desktop_sign_in()

    assert "login" in github_desktop_page.get_current_url()


@pytest.mark.parametrize("window_size", ["desktop", "laptop", "iphone", "android"], indirect=True)
def test_sing_in_mobile(github_mobile_page, window_size):
    github_mobile_page.open()
    github_mobile_page.click_mobile_sign_in()

    assert "login" in github_mobile_page.get_current_url()