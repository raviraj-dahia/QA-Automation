from playwright.sync_api import expect
class LoginPage:
    def __init__(self,page):
        self.page = page 
        
        self.username = page.locator("#user-name")
        self.password = page.locator("#password")
        self.login_button = page.locator("#login-button")
        # self.error_message = page.locator("[data-test='error']")
    
    def open(self):
        self.page.goto("https://www.saucedemo.com/")
        
    def login(self,username,password):
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click() 
    
    def verify_text(self,locate,expected_message):
        expect(self.page.locator(locate)).to_have_text(expected_message)      
        
         