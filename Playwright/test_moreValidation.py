import time

import page
from playwright.sync_api import Page, expect
#Hide/disolay placwholder
def test_MoreValidation(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    page.get_by_role("button",name="Hide").click()
    expect(page.get_by_placeholder("Hide/Show Example"))

#Alert validation  (alerts are not web handled , so we need to create event before you click on confirm button
    page.on("dialog", lambda dialog:dialog.accept())
    page.get_by_role("button", name="Confirm").click()

#Mouse over
    page.locator("#mousehover").hover()
    page.get_by_role("link",name="Top").click()

# Frame handlings
    PageFrame = page.frame_locator("#courses-iframe")
    PageFrame.get_by_role("link",name="All Access plan").click()
    expect(PageFrame.locator("body")).to_contain_text("Happy Subscibers!")
    PageFrame.get_by_text("Happy Subscibers!")  #we can use this also  both are same

    time.sleep(5)
    page.close()

#Check the price of rice is equal to 37.
#identify the price column
#identify rice row
# extract the price of the rice.

def test_webtables(page:Page):
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    # page.locator("th") this we need to keepin for loop
    priceColValue = -1
    for index in range(page.locator("th").count()):
        if page.locator("th").nth(index).filter(has_text="Price").count() > 0:
            priceColValue = index
            print("The price column values is :", priceColValue)
            # print(f"The price column values is: {pricecolvalue}")   -- best suggestion use this
            break

        riceRow = page.locator("tr").filter(has_text="Rice")
        expect(riceRow.locator("td").nth(priceColValue)).to_have_text("37")





