from playwright.sync_api import Page, expect
from .base_page import BasePage

class FormBuilderPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.form_name_input = page.locator('input[name="name"]').or_(page.locator('input[placeholder="Required"][name="name"]'))
        self.create_button = page.get_by_role("button", name="Create & edit", exact=True).or_(page.locator('button[aria-label="Create & edit"]')).or_(page.locator('button[name="submit"]')).first
        
        self.textbox_element = page.get_by_text("Textbox", exact=True).or_(page.locator('[data-element-type="textbox"]'))
        self.file_element = page.get_by_text("Select File", exact=True).or_(page.get_by_text("File Upload", exact=True)).or_(page.locator('[data-element-type="file"]'))
        
        self.canvas_area = page.locator('.canvas-area, [data-drop-zone="true"], .builder-canvas, [data-path="Canvas.area"]')
        self.right_panel = page.locator('.properties-panel, aside.right-panel, [data-path="PropertiesPanel.area"]')

        self.canvas_textbox = self.canvas_area.locator('input[type="text"]')
        self.canvas_file_input = self.canvas_area.locator('input[type="file"]').or_(self.canvas_area.get_by_text("Upload"))
        self.save_button = page.get_by_role("button", name="Save")

    def fill_form_details(self, name: str):
        self.page.wait_for_timeout(2000)
        self.fill_input(self.form_name_input, name)
        self.click_element(self.create_button)
        self.wait_for_page_load()

    def drag_and_drop_textbox(self):
        # Using manual mouse sequence for better compatibility with complex SPAs
        self.textbox_element.hover()
        self.page.mouse.down()
        self.canvas_area.hover()
        self.page.mouse.up()
        self.page.wait_for_timeout(1000)

    def drag_and_drop_file_element(self):
        self.file_element.hover()
        self.page.mouse.down()
        # Move slightly offset to avoid overlapping exactly with the textbox
        self.canvas_area.hover(position={"x": 100, "y": 100})
        self.page.mouse.up()
        self.page.wait_for_timeout(1000)

    def verify_textbox_interactions(self, text_to_enter: str):
        self.click_element(self.canvas_textbox.first)
        expect(self.right_panel).to_be_visible()
        self.fill_input(self.canvas_textbox.first, text_to_enter)
        expect(self.canvas_textbox.first).to_have_value(text_to_enter)

    def verify_file_interactions(self, file_path: str):
        file_locator = self.canvas_area.locator('input[type="file"]')
        if file_locator.count() > 0:
            file_locator.first.set_input_files(file_path)
        else:
            with self.page.expect_file_chooser() as fc_info:
                self.click_element(self.canvas_file_input.first)
            file_chooser = fc_info.value
            file_chooser.set_files(file_path)

    def save_and_verify(self):
        self.click_element(self.save_button)
        confirmation = self.page.locator('.toast-success')
        expect(confirmation).to_be_visible(timeout=10000)
