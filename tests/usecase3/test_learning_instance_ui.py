import time
import pytest
from playwright.sync_api import expect

def test_create_learning_instance_ui(login_page, automation_page, learning_instance_page):
    # Log in
    login_page.goto()
    login_page.login()

    # Navigate to AI / Learning Instance tab
    automation_page.navigate_to_learning_instances()

    # Create Learning Instance
    name = f"Test_LI_{int(time.time())}"
    learning_instance_page.click_create_instance()
    learning_instance_page.fill_instance_details(name, "Automated UI Test")
    learning_instance_page.select_document_type("Invoices")
    learning_instance_page.submit_creation()

    # Validate
    learning_instance_page.verify_instance_exists(name)
