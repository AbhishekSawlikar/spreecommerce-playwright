"""Shared storefront header controls."""

from playwright.sync_api import Locator, Page


class HeaderComponent:
    def __init__(self, page: Page) -> None:
        self.root = page.get_by_role("banner")

    @property
    def search_button(self) -> Locator:
        return self.root.get_by_role("button", name="Open search")

    @property
    def search_field(self) -> Locator:
        return self.root.get_by_role("combobox", name="Search…")

    @property
    def close_search_button(self) -> Locator:
        return self.root.get_by_role("button", name="Close search")

    def open_search(self) -> None:
        self.search_button.click()

    def close_search(self) -> None:
        self.close_search_button.click()
