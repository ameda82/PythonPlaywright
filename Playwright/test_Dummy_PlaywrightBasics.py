import time

import pytest
from playwright.sync_api import Page, expect,Playwright

def test_Practice1(playwright):
    browser= playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com")

def test_shortcut(page:Page):
    page.goto("https://rahulshettyacademy.com")



def test_coreLocators(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3m")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("link",name="terms and conditions").click()
    page.get_by_role("button", name = "Sign In").click()
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible()

    time.sleep(5)
    page.close()

def test_FirefoxValidation1(playwright:Playwright):
    Browser = playwright.firefox.launch(headless=False)
    context = Browser.new_context()
    page=context.new_page()
    page.goto("https://rahulshettyacademy.com")

def test_FirefoxValidation2(playwright:Playwright):
    FirfoxBrowser = playwright.firefox.launch(headless=False)
    page=FirfoxBrowser.new_page()
    page.goto("https://rahulshettyacademy.com")


def test_UIValidation_uiDynamicScripts(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("link", name= "terms and conditions").click()
    page.get_by_role("button", name = "Sign In").click()
    Iphoneproduct = page.locator("app-card").filter(has_text= "iphone X")
    Iphoneproduct.get_by_role("button").click()
    Nokiaprocuct =page.locator("app-card").filter(has_text="Nokia Edge")
    Nokiaprocuct.get_by_role("button").click()
    page.get_by_text("Checkout").click()
    TotalIteams= expect(page.locator(".media-body")).to_have_count(2)
    print(TotalIteams)


    time.sleep(5)
    page.close()

