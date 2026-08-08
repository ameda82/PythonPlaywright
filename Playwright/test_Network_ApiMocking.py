import time

from playwright.sync_api import Playwright, Page, expect

from utils.apiBase import APIUtils   #importing the APIUtils  class

FakePayloadOrderResponse = {"data":[],"message":"No Orders"}
#-> api call from browser-> api call contact server return back response to browser -> browser use response to generate html
def intercept_response(route):
    route.fulfill(
        json=FakePayloadOrderResponse
    )

def test_MockApi(page:Page):
    page.goto("https://rahulshettyacademy.com/client/")

    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-for-customer/*", intercept_response)

    page.locator("#userEmail").fill("m.anilkumar82@gmail.com")
    page.locator("#userPassword").fill("Kumar748@")
    page.locator("#login").click()
    page.get_by_role(role="button", name="ORDERS").click()
    order_text = page.locator(".mt-4").text_content()
    print(order_text)

    time.sleep(5)
    page.close()

def test_session_storage(playwright: Playwright):
    api_utils = APIUtils()   #object we are storing into one variable
    get_token= api_utils.tokenGenarate(playwright)   #i will get token generate method
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page= context.new_page()
    # script_to_inject_token_in_session_local_storage
    page.add_init_script(f"""localStorage.setItem('token','{get_token}')""")
    page.goto("https://rahulshettyacademy.com/client/")
    # click on order page and check this string "Your Orders"
    page.locator("button.btn.btn-custom").nth(1).click()
    #page.get_by_role("button",name ="ORDERS").click()
    expect(page.get_by_text("Your Orders")).to_be_visible()

    time.sleep(5)
    page.close()






