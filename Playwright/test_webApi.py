from playwright.sync_api import Playwright, expect

from pageObject.LoginPage import LoginPage
from utils.apiBase import APIUtils

def test_e2e_web_api(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    context =browser.new_context()
    page= context.new_page()

    #create order -->Capture order Id

    api_utils =APIUtils()   #calling utility  and get the order id from api base class APIUtils(creating object APIUtils()
    #storing in one variable
    orderId =api_utils.createOrder(playwright)  #We can call methods in that class by using object

    #login

    #order history page  -->order is requested

    page.goto("https://rahulshettyacademy.com/client/")
    page.get_by_placeholder("email@example.com").fill("m.anilkumar82@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Kumar748@")
    page.get_by_role("button",name="Login").click()
    page.get_by_role("button",name="ORDERS").click()

    row = page.locator("tr").filter(has_text=orderId)
    row.get_by_role("button",name="View").click()
    expect(page.locator(".tagline").text_content()).to_contain_text("Thank you for Shopping With Us")
    context.close()
    page.close()