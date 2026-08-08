import time
from playwright.sync_api import Page, expect

def test_UIValidation_uiDynamicScripts(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("link", name= "terms and conditions").click()
    page.get_by_role("button", name = "Sign In").click()
    #i want to add this two products "phone X", "Nokia Edge" and verify 2 iteams are showing in card
    Iphoneproduct = page.locator("app-card").filter(has_text="iphone X")
    Iphoneproduct.get_by_role("button").click()
    NokiaEdge = page.locator("app-card").filter(has_text="Nokia Edge")
    NokiaEdge.get_by_role("button").click()
    #erify 2 iteams are showing in card
    page.get_by_text("Checkout").click()
    expect(page.locator(".media-body")).to_have_count(2)

    time.sleep(5)
    page.close()

def test_ChildWindowValidation(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    with page.expect_popup()as newPage_Info:
        page.locator(".blinkingText").first.click()
        childPage=newPage_Info.value
        text = childPage.locator(".red").text_content()
        print(text) #Please email us at mentor@rahulshettyacademy.com with below template to receive response
        words = text.split("at") # this will be in "Please email us " 0 element
        # and this will be in 1 element "mentor@rahulshettyacademy.com with below template to receive response"
        email = words[1].strip().split(" ") [0]  #"mentor@rahulshettyacademy.com with below template to receive response"
        # splitting based on space so mail id will be in 0 element
        assert email == "mentor@rahulshettyacademy.com"
        print(email)

