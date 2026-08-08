
from playwright.sync_api import  expect, Page

def test_MutltipulTestCases1(page):
    page.goto("https://rahulshettyacademy.com/client/")
    page.get_by_placeholder("email@example.com").fill("m.anilkumar82@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Kumar748@")
    page.get_by_role("button" ,name="Login").click()
    expect(page.locator(".blink_me")).to_contain_text("User can only see maximum 9 products on a page")
    page.close()


from playwright.sync_api import  expect, Page
def test_MutltipulTestCases2(page):
    page.goto("https://rahulshettyacademy.com/client/")
    page.get_by_placeholder("email@example.com").fill("m.anilkumar82@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Kumar748@")
    page.get_by_role("button" ,name="Login").click()
    expect(page.locator("#res")).to_contain_text("Showing 3 results")
    page.close()

from playwright.sync_api import  expect, Page
def test_MutltipulTestCases3(page):
    page.goto("https://rahulshettyacademy.com/client/")
    page.get_by_placeholder("email@example.com").fill("m.anilkumar82@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Kumar748@")
    page.get_by_role("button" ,name="Login").click()
    expect(page.locator(".card-body b").first).to_contain_text("ADIDAS ORIGINAL")
    page.close()


from playwright.sync_api import  expect, Page
def test_MutltipulTestCases4(page):
    page.goto("https://rahulshettyacademy.com/client/")
    page.get_by_placeholder("email@example.com").fill("m.anilkumar82@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Kumar748@")
    page.get_by_role("button" ,name="Login").click()
    expect(page.locator(".card-body b").nth(1)).to_contain_text("ZARA COAT 3")
    page.close()