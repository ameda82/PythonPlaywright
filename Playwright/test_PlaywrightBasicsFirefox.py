import time
import pytest
from playwright.sync_api import expect,Page,Playwright

@pytest.mark.smoke
def test_coreLocators2(playwright:Playwright):
    firefox_browser = playwright.firefox
    browser = firefox_browser.launch(headless=False)
    page = browser.new_page()
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("link", name= "terms and conditions").click()
    page.get_by_role("button", name = "Sign In").click()
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible()
    #time.sleep(5)
    #page.close()



