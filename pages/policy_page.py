"""Read-only public policy page object."""

from playwright.sync_api import Page

from pages.base_page import BasePage


class PolicyPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

    def open(self, path: str) -> None:
        self.open_path(path)
