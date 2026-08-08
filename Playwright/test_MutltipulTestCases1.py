from playwright.sync_api import expect

def test_MutltipulTestCases1(logged_in_page):
    expect(logged_in_page.locator(".blink_me")).to_contain_text("User can only see maximum 9 products on a page")