import time

import pytest
from playwright.sync_api import Page

def test_RPractice1(playwright):
    browser= playwright.chromium.launch(headless=False,slow_mo=5000)
    const=browser.new_context()
    page=const.new_page()
    page.goto("https://playwright.dev/python")
    page.screenshot(path="screenshots/step1_homepage.png")   #to get the screen shots
    browser.close()

def test_RPractice2(page:Page):
    # Start tracing
    page.context.tracing.start(
        screenshots=True,
        snapshots=True,
        sources=True
    )
    page.goto("https://playwright.dev/python")
    page.get_by_role("link",name= "Docs").click()
    time.sleep(2)
    print("Docs",page.url)
    #page.pause()
    # Stop tracing and save trace
    page.context.tracing.stop(
        path="trace.zip"
    )
