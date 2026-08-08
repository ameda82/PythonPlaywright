import json

import pytest
from playwright.sync_api import Playwright, expect

from pageObject.DashboardPage import DashboardPage
from pageObject.LoginPage import LoginPage
from utils.apiBase import APIUtils

#Json_file -> util->access_into_test.
with open('Playwright/Data/Credentials.json') as f:
    test_data = json.load(f)
    print(test_data)
    user_credentials_list = test_data['user_credentials']
@pytest.mark.parametrize('user_credentials',user_credentials_list)


def test_e2e_web_api(playwright:Playwright, user_credentials):
    userName = user_credentials["userEmail"]
    password = user_credentials["userPassword"]
    browser = playwright.chromium.launch(headless=False)
    context =browser.new_context()
    page= context.new_page()


    #create order -->Capture order Id 

    api_utils =APIUtils()   #calling utility  and get the order id from api base class APIUtils(creating object APIUtils()
    #storing in one variable
    orderId =api_utils.createOrder(playwright)  #We can call methods in that class by using object

    #login
    loginPage = LoginPage(page)  #object for loginpage
    loginPage.navigate()
    loginPage.login(userName, password)
    # DashBoard Page
    dashboardPage = DashboardPage(page)
    dashboardPage.selectOrdersNavLink()

    row = page.locator("tr").filter(has_text=orderId)
    row.get_by_role("button",name="View").click()
    expect(page.locator(".tagline")).to_contain_text("Thank you for Shopping With Us")
    context.close()
    page.close()