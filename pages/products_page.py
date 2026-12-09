"""Product catalog page object."""

import re

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class ProductsPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.heading = page.get_by_role("heading", name="All Products", exact=True)
        self.product_count = page.get_by_text(re.compile(r"^\d+ products$"))
        self.product_images = page.get_by_role("main").get_by_role("img")

    def open(self) -> None:
        self.open_path("products")

    @property
    def filters(self) -> Locator:
        return self.page.get_by_role("main").get_by_role(
            "button", name=re.compile(r"^(Color|Fits|Price|Availability)$")
        )
