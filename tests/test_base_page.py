from unittest.mock import Mock

from pages.base_page import BasePage


def test_open_preserves_configured_homepage_query(monkeypatch) -> None:
    url = "https://demo.spreecommerce.org/us/en?affid=example"
    monkeypatch.setattr("pages.base_page.BASE_URL", url)
    page = Mock()

    BasePage(page).open_path()

    page.goto.assert_called_once_with(url)


def test_open_path_stays_within_locale_storefront(monkeypatch) -> None:
    monkeypatch.setattr(
        "pages.base_page.BASE_URL",
        "https://demo.spreecommerce.org/us/en?affid=example",
    )
    page = Mock()

    BasePage(page).open_path("products")

    page.goto.assert_called_once_with("https://demo.spreecommerce.org/us/en/products")
