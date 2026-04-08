from playwright.sync_api import Page, expect
from .base_page import BasePage

class LearningInstancePage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.create_li_button = (
            page.get_by_role("button", name="Create instance")
            .or_(page.get_by_role("button", name="Create Learning Instance"))
            .or_(page.get_by_role("button", name="Create"))
            .or_(page.locator('button[name="create-instance"]'))
            .or_(page.locator('button[aria-label*="Create"]'))
            .first
        )
        self.instance_name_input = page.locator('input[name="name"]').or_(page.locator('input[placeholder="Required"]')).or_(page.get_by_label("Instance name"))
        self.description_input = page.get_by_label("Description").or_(page.locator('textarea[name="description"]'))
        self.document_type_dropdown = page.get_by_label("Document type").or_(page.locator('.rio-select'))
        self.submit_button = page.get_by_role("button", name="Create instance").last
        
        self.instance_table = page.locator('table, .learning-instances-list')

    def click_create_instance(self):
        self.click_element(self.create_li_button)
        self.page.wait_for_timeout(2000)

    def fill_instance_details(self, name: str, description: str = ""):
        self.fill_input(self.instance_name_input, name)
        if description:
            self.fill_input(self.description_input, description)
            
    def select_document_type(self, doc_type: str = "Invoices"):
        self.click_element(self.document_type_dropdown)
        self.page.get_by_text(doc_type, exact=True).click()

    def submit_creation(self):
        self.click_element(self.submit_button)
        self.wait_for_page_load()

    def verify_instance_exists(self, name: str):
        expect(self.instance_table).to_contain_text(name)
