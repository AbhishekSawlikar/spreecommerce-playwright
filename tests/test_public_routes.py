"""Data-driven regression checks for public storefront route templates."""

import re
from urllib.parse import urlsplit

import pytest
from playwright.sync_api import Page, expect

from config.settings import BASE_URL
from pages.base_page import BasePage
from pages.page_factory import PAGE_OBJECT_TYPES, PageObjectFactory
from pages.route_registry import (
    PUBLIC_ROUTES,
    ROUTES_BY_TEMPLATE,
    PageTemplate,
    PublicRoute,
)


def _assert_route_template(
    page: Page, route: PublicRoute, page_objects: PageObjectFactory
) -> None:
    page_object = page_objects.for_route(route)
    if route.template in {
        PageTemplate.HOME,
        PageTemplate.PRODUCT_CATALOG,
        PageTemplate.COLLECTION_INDEX,
        PageTemplate.SELLER_INDEX,
        PageTemplate.WHOLESALE_PORTAL,
        PageTemplate.WHOLESALE_APPLICATION,
        PageTemplate.WHOLESALE_SIGN_IN,
    }:
        page_object.open()
    else:
        page_object.open(route.path)

    expect(page).to_have_title(re.compile(r"Spree Demo$"))
    locale_path = urlsplit(BASE_URL).path.rstrip("/")
    expected_path = locale_path + ("" if route.path == "/" else route.path)
    expect(page).to_have_url(
        re.compile(r".*" + re.escape(expected_path) + r"/?(?:\?.*)?$")
    )

    if route.template == PageTemplate.HOME:
        expect(page_object.heading).to_be_visible()
        expect(page_object.shop_all_link).to_be_visible()
    elif route.template == PageTemplate.PRODUCT_CATALOG:
        expect(page_object.heading).to_be_visible()
        expect(page_object.product_count).to_be_visible()
        expect(page_object.product_images.first).to_be_visible()
    elif route.template == PageTemplate.PRODUCT_DETAIL:
        expect(page_object.page_heading).to_be_visible()
        expect(page_object.price.first).to_be_visible()
        expect(page_object.add_to_cart_button).to_be_visible()
    elif route.template == PageTemplate.CATEGORY:
        expect(page_object.page_heading).to_be_visible()
        expect(page_object.breadcrumb).to_be_visible()
    elif route.template == PageTemplate.COLLECTION_INDEX:
        expect(page_object.page_heading).to_have_text("Collections")
        expect(page_object.collection_count).to_be_visible()
    elif route.template == PageTemplate.COLLECTION_DETAIL:
        expect(page_object.page_heading).to_be_visible()
        expect(page_object.breadcrumb).to_be_visible()
    elif route.template == PageTemplate.SELLER_INDEX:
        expect(page_object.page_heading).to_have_text("Sellers")
        expect(page_object.seller_count).to_be_visible()
    elif route.template == PageTemplate.SELLER_DETAIL:
        expect(page_object.page_heading).to_be_visible()
        expect(page_object.about_region).to_be_visible()
        expect(page_object.products_region).to_be_visible()
    elif route.template == PageTemplate.POLICY_DOCUMENT:
        expect(page_object.page_heading).to_be_visible()
    elif route.template == PageTemplate.WHOLESALE_PORTAL:
        expect(page_object.heading).to_be_visible()
    elif route.template == PageTemplate.WHOLESALE_APPLICATION:
        expect(page_object.application_title).to_be_visible()
        expect(page_object.fields).to_have_count(6)
    elif route.template == PageTemplate.WHOLESALE_SIGN_IN:
        expect(page_object.heading).to_be_visible()
        expect(page_object.email_field).to_be_visible()
        expect(page_object.password_field).to_be_visible()


@pytest.mark.regression
@pytest.mark.parametrize(
    "route",
    PUBLIC_ROUTES,
    ids=lambda route: f"{route.template.value}:{route.path.strip('/') or 'home'}",
)
def test_public_storefront_route_renders_its_template(
    page: Page, page_objects: PageObjectFactory, route: PublicRoute
) -> None:
    """Verify every sitemap and navigation-discovered public URL without submitting forms."""
    _assert_route_template(page, route, page_objects)


def test_route_registry_has_unique_classified_public_paths() -> None:
    paths = [route.path for route in PUBLIC_ROUTES]

    assert len(paths) == 133
    assert len(paths) == len(set(paths))
    assert all(path.startswith("/") for path in paths)
    assert not any(
        path.startswith(("/account", "/cart", "/checkout")) for path in paths
    )
    assert {route.template for route in PUBLIC_ROUTES} == set(PageTemplate)
    assert set(PAGE_OBJECT_TYPES) == set(PageTemplate)
    assert {
        template: len(paths) for template, paths in ROUTES_BY_TEMPLATE.items()
    } == {
        PageTemplate.HOME: 1,
        PageTemplate.PRODUCT_CATALOG: 1,
        PageTemplate.PRODUCT_DETAIL: 70,
        PageTemplate.CATEGORY: 41,
        PageTemplate.COLLECTION_INDEX: 1,
        PageTemplate.COLLECTION_DETAIL: 3,
        PageTemplate.SELLER_INDEX: 1,
        PageTemplate.SELLER_DETAIL: 8,
        PageTemplate.POLICY_DOCUMENT: 4,
        PageTemplate.WHOLESALE_PORTAL: 1,
        PageTemplate.WHOLESALE_APPLICATION: 1,
        PageTemplate.WHOLESALE_SIGN_IN: 1,
    }
