"""Category listing page object."""

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class CategoryPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

    @property
    def breadcrumb(self) -> Locator:
        return self.main.get_by_role("navigation", name="Breadcrumb")

    def open(self, path: str) -> None:
        self.open_path(path)
