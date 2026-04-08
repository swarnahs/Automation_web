import pytest
import os
from dotenv import load_dotenv
from pages.login_page import LoginPage
from pages.automation_page import AutomationPage
from pages.task_bot_page import TaskBotPage
from pages.form_builder_page import FormBuilderPage
from pages.learning_instance_page import LearningInstancePage
from utils.api_client import ApiClient

load_dotenv()

@pytest.fixture(scope="session", autouse=True)
def load_env():
    load_dotenv()

@pytest.fixture(scope="session")
def base_url():
    return os.environ.get("BASE_URL", "https://community.cloud.automationanywhere.digital")

@pytest.fixture
def login_page(page):
    return LoginPage(page)

@pytest.fixture
def automation_page(page):
    return AutomationPage(page)

@pytest.fixture
def task_bot_page(page):
    return TaskBotPage(page)

@pytest.fixture
def form_builder_page(page):
    return FormBuilderPage(page)

@pytest.fixture
def learning_instance_page(page):
    return LearningInstancePage(page)

@pytest.fixture
def api_client(playwright, base_url):
    request_context = playwright.request.new_context()
    yield ApiClient(request_context, base_url)
    request_context.dispose()
