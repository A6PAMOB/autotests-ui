import pytest
from playwright.sync_api import Page, Playwright, expect


@pytest.fixture
def chromium_page(playwright: Playwright) -> Page:
    browser = playwright.chromium.launch(headless=False)
    yield browser.new_page()
    browser.close()


@pytest.fixture(scope="session")
def initialize_browser_state(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration")

    registration_email_input = page.get_by_test_id("registration-form-email-input").locator("input")
    registration_email_input.fill("user.name@yandex.ru")

    registration_username_input = page.get_by_test_id("registration-form-username-input").locator("input")
    registration_username_input.fill("UserName")

    registration_password_input = page.get_by_test_id("registration-form-password-input").locator("input")
    registration_password_input.fill("P@ssw0rd")

    registration_button = page.get_by_test_id("registration-page-registration-button")
    registration_button.click()

    expect(page).to_have_url("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/dashboard")
    context.storage_state(path="browser-state.json")

    context.close()
    browser.close()


@pytest.fixture
def chromium_page_with_state(initialize_browser_state, playwright: Playwright) -> Page:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context(storage_state="browser-state.json")
    yield context.new_page()
    context.close()
    browser.close()
