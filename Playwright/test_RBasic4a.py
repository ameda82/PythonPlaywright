import time

from playwright.sync_api import Page


def test_RBasic4a (page:Page):
    page.goto("https://bootswatch.com/default/")
    page.locator("nav.bg-dark a.nav-link.active").highlight()
    #time.sleep(4)
    page.close()