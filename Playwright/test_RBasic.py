import time

import pytest
from playwright.sync_api import Page

def test_RPractice1(playwright):
    browser= playwright.chromium.launch(headless=False,slow_mo=5000)
    const=browser.new_context()
    page=const.new_page()
    page.goto("https://playwright.dev/python")
    browser.close()

def test_RPractice2(page:Page):
    page.goto("https://playwright.dev/python")
    page.get_by_role("link",name= "Docs").click()
    time.sleep(2)
    print("Docs",page.url)
    #page.pause()