"""Common navigation helpers for storefront page objects."""

from urllib.parse import urljoin

from playwright.sync_api import Locator, Page

from config.settings import BASE_URL
from pages.header_component import HeaderComponent


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.header = HeaderComponent(page)

    @property
    def main(self) -> Locator:
        return self.page.get_by_role("main")

    @property
    def page_heading(self) -> Locator:
        return self.main.get_by_role("heading", level=1)

    def open_path(self, path: str = "") -> None:
        """Navigate within the configured locale storefront."""
        if not path:
            self.page.goto(BASE_URL)
            return

        storefront_root = f"{BASE_URL.split('?', maxsplit=1)[0].rstrip('/')}/"
        url = urljoin(storefront_root, path.lstrip("/"))
        self.page.goto(url)

