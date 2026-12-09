"""Home page object for the Spree demo storefront."""

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class HomePage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.heading = page.get_by_role(
            "heading", name="Spree Demo Storefront", exact=True
        )
        self.shop_all_link = page.get_by_role("link", name="Shop All", exact=True)

    def open(self) -> None:
        self.open_path()

    def open_all_products(self) -> None:
        self.shop_all_link.click()

    def category_link(self, category: str) -> Locator:
        return self.page.get_by_role("navigation", name="Category navigation").get_by_role(
            "link", name=category, exact=True
        )
