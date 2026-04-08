from playwright.sync_api import Page
from .base_page import BasePage

class AutomationPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.automation_menu = page.locator('a[name="automations"]').or_(page.get_by_role("link", name="Automation", exact=True)).first
        # Narrow down to the specific 'Create' button that opens the menu for bots/forms
        self.create_dropdown = page.get_by_role("button", name="Create", exact=True).or_(page.locator('button[aria-label="Create"]')).filter(has_not=page.locator('[name="folder-create"]')).first
        self.task_bot_option = page.locator('button:has-text("Task Bot…")').or_(page.get_by_role("menuitem", name="Task Bot…")).first
        self.form_option = page.locator('button:has-text("Form…")').or_(page.get_by_role("menuitem", name="Form…")).first
        self.ai_menu_item = page.get_by_role("button", name="AI").or_(page.get_by_role("link", name="Document Automation")).or_(page.get_by_label("AI")).or_(page.locator('a[name="module-cognitive-iqbot-learning-instances"]')).first

    def navigate_to_automation(self):
        self.click_element(self.automation_menu)
        self.wait_for_page_load()

    def select_task_bot(self):
        # Ensure the create dropdown is visible and click it
        self.create_dropdown.wait_for(state="visible", timeout=15000)
        self.create_dropdown.click()
        self.page.wait_for_timeout(1000)
        
        # Select Task Bot from the revealed menu
        self.task_bot_option.wait_for(state="visible", timeout=10000)
        self.task_bot_option.click(force=True)

    def select_form(self):
        self.create_dropdown.wait_for(state="visible", timeout=15000)
        self.create_dropdown.click()
        self.page.wait_for_timeout(1000)
        
        self.form_option.wait_for(state="visible", timeout=10000)
        self.form_option.click(force=True)

    def navigate_to_learning_instances(self):
        # Using force=True because sidebar items often overlap in A360
        self.ai_menu_item.click(force=True)
        self.wait_for_page_load()
