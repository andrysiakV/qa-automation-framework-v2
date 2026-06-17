from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage


def test_valid_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login = LoginPage(page)

        login.open()
        login.login("tomsmith", "SuperSecretPassword!")

        assert "You logged into a secure area!" in login.message()

        browser.close()


def test_invalid_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login = LoginPage(page)

        login.open()
        login.login("tomsmith", "wrongpassword")

        assert "Your password is invalid!" in login.message()

        browser.close()


def test_logout():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login = LoginPage(page)

        login.open()
        login.login("tomsmith", "SuperSecretPassword!")
        login.logout()

        assert "You logged out of the secure area!" in login.message()

        browser.close()