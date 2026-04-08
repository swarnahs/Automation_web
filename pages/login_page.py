import os
from playwright.sync_api import Page
from .base_page import BasePage

class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.username_input = page.get_by_placeholder("Username")
        self.password_input = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Log in").or_(page.get_by_role("button", name="Login"))

    def goto(self):
        base_url = os.environ.get("BASE_URL", "https://community.cloud.automationanywhere.digital")
        self.page.goto(base_url)
        self.wait_for_page_load()

    def login(self, username=None, password=None):
        user = username or os.environ.get("AA_USERNAME", "")
        pwd = password or os.environ.get("AA_PASSWORD", "")
        
        self.fill_input(self.username_input.or_(self.page.locator('input[name="username"]')), user)
        self.fill_input(self.password_input.or_(self.page.locator('input[name="password"]')), pwd)
        
        # Adding delay for slow framework update or soft bot checks
        self.page.wait_for_timeout(2000)
        self.click_element(self.login_button)
        self.wait_for_page_load()
