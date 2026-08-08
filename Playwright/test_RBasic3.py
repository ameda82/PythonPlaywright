import time
from playwright.sync_api import Page, expect


def test_RBasic3 (page:Page):
    page.goto("https://unsplash.com/")
    page.get_by_alt_text("Person holding phon").click()
    time.sleep(2)
    page.close()

def test_RBasic3b(page:Page):
    page.goto("https://bootswatch.com/default/")
    page.get_by_title("attribute")  #page.get_by_title
    #expect(page.get_by_text("Default")).to_be_visible() #Default
    expect(page.locator(".btn-success").first).to_be_visible()  #css using class
    expect(page.locator("h1", has_text="Default")).to_be_visible()   #css using tag
    #expect(page.locator(".btn-success")).to_be_visible()
    #page.locator("#carbonads").highlight()
    #expect(page.locator("#carbonads")).to_be_visible() #css using id
    #page.locator("input[readonly]").highlight()
    expect(page.locator("input[readonly]").first).to_be_visible() #css using tag ana attribute input is tag and readonly attribute
    expect(page.locator("input[value='correct value']").first).to_be_visible()#Attribute and corresponding value
    time.sleep(2)
    #page.close()
