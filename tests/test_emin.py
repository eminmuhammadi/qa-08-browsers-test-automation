from playwright.sync_api import expect

def test_users_can_login(page):
    page.goto("https://www.saucedemo.com") # yeni sehife acir ve ora yonlendirir

    # Methodlar - https://playwright.dev/python/docs/api/class-locator#locator-click
    page.locator("#user-name").fill("standard_user") # username inputu doldurur
    page.locator("#password").fill("secret_sauce") # sifre inputu doldurur
    page.locator("#login-button").click() # login duymesine klikleyir

    # Assertion (netice)
    # https://playwright.dev/python/docs/test-assertions#list-of-assertions
    expect(page.locator("span[data-test='title']")).to_contain_text("Products")
    
