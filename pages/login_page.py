from playwright.sync_api import Page


class LoginPage:

    def __init__(self, page: Page):
        self.page = page

    username = "input[name='username']"
    password = "input[name='password']"
    login_btn = "button[type='submit']"

    def open(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    def login(self, username, password):
        self.page.fill(self.username, username)
        self.page.fill(self.password, password)
        self.page.click(self.login_btn)
        