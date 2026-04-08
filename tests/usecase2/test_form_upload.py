import time
import os
from playwright.sync_api import expect

def test_form_upload(login_page, automation_page, form_builder_page):
    login_page.goto()
    login_page.login()

    # Navigate to Automation -> Create Form
    automation_page.navigate_to_automation()
    automation_page.select_form()

    # Fill details
    form_name = f"Test_Form_Py_{int(time.time())}"
    form_builder_page.fill_form_details(form_name)

    # Verify we are on Form Builder canvas
    expect(form_builder_page.canvas_area).to_be_visible()

    # Drag and Drop
    form_builder_page.drag_and_drop_textbox()
    form_builder_page.drag_and_drop_file_element()

    # Validate canvas interactions
    form_builder_page.verify_textbox_interactions("Sample text Py")

    sample_file_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../fixtures/sample_upload.txt'))
    form_builder_page.verify_file_interactions(sample_file_path)

    # Save
    form_builder_page.save_and_verify()
