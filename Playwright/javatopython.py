import pytest
from playwright.sync_api import Page, expect


def test_browser_context_validating_error_login(page: Page):
    # Defining our locators
    user_name = page.locator('#username')
    sign_in = page.locator("#signInBtn")
    card_titles = page.locator(".card-body a")

    # Navigate to the target page
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    print(page.title())

    # Login with incorrect credentials
    # 'press_sequentially' replaces JS '.type()' for simulating keystrokes
    user_name.press_sequentially("rahulshetty")
    page.locator("[type='password']").press_sequentially("Learning@830$3mK2")
    sign_in.click()

    # Validate error message
    expect(page.locator("[style*='block']")).to_contain_text('Incorrect')

    # Login with correct credentials
    user_name.fill("")
    user_name.fill("rahulshettyacademy")
    sign_in.click()

    # Log text from the first two card titles
    print(card_titles.first.text_content())
    print(card_titles.nth(1).text_content())

    # Extract all text contents at once
    all_titles = card_titles.all_text_contents()
    print(all_titles)
