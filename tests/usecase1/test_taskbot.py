import time
import pytest
from playwright.sync_api import expect

def test_create_taskbot(login_page, automation_page, task_bot_page):
    # Log in
    login_page.goto()
    # Note: If manual login is needed due to bot evasion, you can run page.pause() here
    login_page.login()

    # Navigate to Automation
    automation_page.navigate_to_automation()

    # Select Task Bot
    automation_page.select_task_bot()

    # Fill mandatory fields
    bot_name = f"Test_TaskBot_Py_{int(time.time())}"
    task_bot_page.fill_bot_details(name=bot_name, description="Python Automation Test")
    task_bot_page.click_create()

    # Wait for builder UI
    expect(task_bot_page.actions_search).to_be_visible(timeout=30000)

    # Add Message Box
    task_bot_page.add_message_box_action()

    # Verify right panel
    task_bot_page.verify_right_panel_interaction()

    # Save and verify
    task_bot_page.save_task_bot()
    task_bot_page.verify_success_confirmation()
