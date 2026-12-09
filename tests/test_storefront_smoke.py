import re

import pytest
from playwright.sync_api import Page, expect

from pages.home_page import HomePage
from pages.products_page import ProductsPage


@pytest.mark.smoke
def test_homepage_loads(page: Page) -> None:
    home = HomePage(page)

    home.open()

    expect(page).to_have_title(re.compile(r"Spree Demo"))
    expect(home.heading).to_be_visible()
    expect(home.shop_all_link).to_be_visible()


@pytest.mark.smoke
def test_shop_all_opens_product_catalog(page: Page) -> None:
    home = HomePage(page)
    home.open()
    home.open_all_products()

    products = ProductsPage(page)
    expect(products.heading).to_be_visible()
    expect(products.product_count).to_be_visible()
    expect(products.product_images.first).to_be_visible()
    expect(page).to_have_url(re.compile(r"/us/en/products(?:\?.*)?$"))


@pytest.mark.smoke
def test_header_search_can_be_opened_and_closed(page: Page) -> None:
    home = HomePage(page)
    home.open()

    home.header.open_search()
    expect(home.header.search_field).to_be_visible()

    home.header.close_search()
    expect(home.header.search_field).to_be_hidden()
