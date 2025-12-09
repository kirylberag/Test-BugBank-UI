import pytest
from playwright.sync_api import Page
from pages.main_page_auth import MainPageAuth
from pages.main_page_reg import MainPageReg
from pages.personal_account_page import PersonalAccountPage


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        # "record_video_dir": "videos/",              # папка для видео
        "record_video_size": {"width": 1500, "height": 800},
        "viewport": {"width": 1500, "height": 800}
    }

@pytest.fixture()
def main_page_auth(page: Page):
    return MainPageAuth(page)

@pytest.fixture()
def main_page_reg(page: Page):
    return MainPageReg(page)

@pytest.fixture()
def personal_account_page(page: Page):
    return PersonalAccountPage(page)
