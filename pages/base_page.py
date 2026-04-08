from playwright.sync_api import Page, Locator, expect

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def wait_for_page_load(self):
        self.page.wait_for_load_state("load")

    def click_element(self, locator: Locator):
        locator.wait_for(state="visible")
        locator.click()
        self.page.wait_for_timeout(500)

    def fill_input(self, locator: Locator, text: str):
        locator.wait_for(state="visible")
        locator.click()
        locator.clear()
        locator.press_sequentially(text, delay=50)

    def assert_element_visible(self, locator: Locator):
        expect(locator).to_be_visible()
