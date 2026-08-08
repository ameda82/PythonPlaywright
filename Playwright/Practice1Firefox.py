#from playwright.sync_api import Playwright,page,expect,Playwright
from playwright.sync_api import expect,Page,Playwright



def test_practice1(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page= context.new_page()
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill ("rahulshettyacademy")
    page.get_by_label("password").fill("rahulshettyacademy")
    page.locator("#terms").check()
    page.get_by_role("button",name="Sign In").click()





