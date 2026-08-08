import time
from playwright.sync_api import Page
def test_RBasic2(page:Page):
    page.goto("https://bootswatch.com/default/")
    page.screenshot(path="test-results/homepage.png")
    page.get_by_role("button",name="Default button")  #Button
    page.get_by_role("heading",name="Heading 2") #heading
    page.get_by_role("radio",name="Option one is this and that—be sure to include why it's great").click()#radio button
    page.get_by_role("checkbox",name="Default checkbox").check() #check box
    #page.get_by_role("checkbox",name="abc checkbox").check() #negative scenario
    email =page.get_by_label("Email address")  #get by label
    #email.highlight()
    page.get_by_placeholder("Password") #place holder
    #page.get_by_placeholder("Password").nth(0).fill("abcdefgh")  # place holder
    #page.pause()   #inspector mode will open
    #time.sleep(5)
    #page.get_by_text("with faded secondary text").highlight()  #get by text
    time.sleep(5)
    assert page.get_by_text("Example body text").is_visible()


    #page.close()

