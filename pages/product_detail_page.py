"""Product detail page object."""

import re

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class ProductDetailPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

    @property
    def price(self) -> Locator:
        return self.main.get_by_text(re.compile(r"^\$\d"))

    @property
    def add_to_cart_button(self) -> Locator:
        return self.main.get_by_role("button", name="Add to Cart", exact=True)

    def open(self, path: str) -> None:
        self.open_path(path)
