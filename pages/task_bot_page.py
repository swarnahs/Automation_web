from playwright.sync_api import Page, expect
from .base_page import BasePage

class TaskBotPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.name_input = page.locator('input[name="name"]').or_(page.locator('input[placeholder="Required"][name="name"]'))
        self.description_input = page.get_by_label("Description").or_(page.locator('textarea[name="description"]')).or_(page.locator('.rio-text-area textarea'))
        self.create_and_edit_button = page.get_by_role("button", name="Create & edit", exact=True).or_(page.locator('button[aria-label="Create & edit"]')).or_(page.locator('button[name="submit"]')).first
        
        self.actions_search = page.get_by_placeholder("Search for actions").or_(page.locator('input[aria-label*="Search actions"]')).or_(page.locator('input[aria-label*="Search for actions"]')).or_(page.locator('.action-palette-search input')).or_(page.locator('.rio-search-box input')).or_(page.locator('[data-path="SearchBox.input"]'))
        self.message_box_action = page.get_by_text("Message Box", exact=True).or_(page.locator('.action-item:has-text("Message Box")')).or_(page.locator('[data-path="ActionPalette.item"]:has-text("Message Box")'))
        
        self.save_button = page.get_by_role("button", name="Save")
        self.confirmation_toast = page.locator('.toast-success, [role="alert"], .notification-message')

    def fill_bot_details(self, name: str, description: str = ""):
        self.page.wait_for_timeout(2000)
        self.fill_input(self.name_input, name)
        if description:
            self.fill_input(self.description_input, description)

    def click_create(self):
        self.click_element(self.create_and_edit_button)
        self.wait_for_page_load()

    def add_message_box_action(self):
        self.fill_input(self.actions_search, "Message Box")
        self.message_box_action.wait_for(state="visible")
        self.message_box_action.dblclick()

    def verify_right_panel_interaction(self):
        # Verify right panel header/region
        properties_panel = self.page.get_by_role("region", name="Properties").or_(self.page.locator('.properties-panel')).first
        expect(properties_panel).to_be_visible()
        
        # Verify window title
        window_title_input = self.page.get_by_label("Window title").or_(self.page.locator('input[name="windowTitle"]')).first
        expect(window_title_input).to_be_visible()
        self.fill_input(window_title_input, "A360 Automation Message")

        # Verify message to display
        message_input = self.page.get_by_label("Message to display").or_(self.page.locator('textarea[name="message"]')).first
        expect(message_input).to_be_visible()
        self.fill_input(message_input, "Automated Test Message Python")

    def save_task_bot(self):
        self.click_element(self.save_button)

    def verify_success_confirmation(self):
        expect(self.confirmation_toast).to_be_visible()
