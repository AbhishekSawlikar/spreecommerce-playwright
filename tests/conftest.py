import pytest
from playwright.sync_api import Page

from config.settings import DEFAULT_TIMEOUT_MS
from pages.page_factory import PageObjectFactory


@pytest.fixture(autouse=True)
def set_default_timeout(page: Page) -> None:
    page.set_default_timeout(DEFAULT_TIMEOUT_MS)


@pytest.fixture
def page_objects(page: Page) -> PageObjectFactory:
    return PageObjectFactory(page)
