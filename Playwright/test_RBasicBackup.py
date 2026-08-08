import pytest
from playwright.sync_api import Page

def test_RPractice1(playwright):
    browser= playwright.chromium.launch(headless=False,slow_mo=500)
    const=browser.new_context()
    page=const.new_page()
    page.goto("https://rahulshettyacademy.com")
    browser.close()

def test_RPractice2(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.close()


#pytest test_RBasicBackup.py --headed