"""Collection index and detail page objects."""

import re

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class CollectionsPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

    @property
    def collection_count(self) -> Locator:
        return self.main.get_by_text(re.compile(r"^\d+ collections$"))

    def open(self) -> None:
        self.open_path("collections")


class CollectionDetailPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

    @property
    def breadcrumb(self) -> Locator:
        return self.main.get_by_role("navigation", name="Breadcrumb")

    def open(self, path: str) -> None:
        self.open_path(path)
