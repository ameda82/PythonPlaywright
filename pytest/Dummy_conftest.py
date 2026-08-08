import pytest
from playwright.sync_api import Page


@pytest.fixture()
def logged_in_page(page: Page) -> Page:
    """Fixture to navigate and log in automatically before each test."""
    page.goto("https://rahulshettyacademy.com/client/")
    page.get_by_placeholder("email@example.com").fill("m.anilkumar82@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Kumar748@")
    page.get_by_role("button", name="Login").click()

    # Pass the authenticated page object over to the test case
    yield page
