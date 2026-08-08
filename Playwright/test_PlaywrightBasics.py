import time

from playwright.sync_api import Page

#def test_playweight_basics(playwright):
    #browser = playwright.cromium.launch()
    #context= browser.newcontext()
    #page = context.newpage()
    #page.goto("https://rahulshettyacademy.com")
    #browser.close()

def test_playwright_shortcut(page: Page):
    page.goto("https://rahulshettyacademy.com")
    page.close()

def test_coreLocators(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("link", name= "terms and conditions").click()
    page.get_by_role("button", name = "Sign In").click()
    time.sleep(5)
    page.close()

