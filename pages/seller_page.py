"""Seller index and profile page objects."""

import re

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class SellersPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

    @property
    def seller_count(self) -> Locator:
        return self.main.get_by_text(re.compile(r"^\d+ sellers$"))

    def open(self) -> None:
        self.open_path("sellers")


class SellerDetailPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

    @property
    def about_region(self) -> Locator:
        return self.main.get_by_role("region", name="About")

    @property
    def products_region(self) -> Locator:
        return self.main.get_by_role("region", name="Products")

    def open(self, path: str) -> None:
        self.open_path(path)
