"""Factory for page objects used by shared pytest fixtures and route checks."""

from playwright.sync_api import Page

from pages.base_page import BasePage
from pages.category_page import CategoryPage
from pages.collection_page import CollectionDetailPage, CollectionsPage
from pages.home_page import HomePage
from pages.policy_page import PolicyPage
from pages.product_detail_page import ProductDetailPage
from pages.products_page import ProductsPage
from pages.route_registry import PageTemplate, PublicRoute
from pages.seller_page import SellerDetailPage, SellersPage
from pages.wholesale_page import (
    WholesaleApplicationPage,
    WholesalePortalPage,
    WholesaleSignInPage,
)


PAGE_OBJECT_TYPES: dict[PageTemplate, type[BasePage]] = {
    PageTemplate.HOME: HomePage,
    PageTemplate.PRODUCT_CATALOG: ProductsPage,
    PageTemplate.PRODUCT_DETAIL: ProductDetailPage,
    PageTemplate.CATEGORY: CategoryPage,
    PageTemplate.COLLECTION_INDEX: CollectionsPage,
    PageTemplate.COLLECTION_DETAIL: CollectionDetailPage,
    PageTemplate.SELLER_INDEX: SellersPage,
    PageTemplate.SELLER_DETAIL: SellerDetailPage,
    PageTemplate.POLICY_DOCUMENT: PolicyPage,
    PageTemplate.WHOLESALE_PORTAL: WholesalePortalPage,
    PageTemplate.WHOLESALE_APPLICATION: WholesaleApplicationPage,
    PageTemplate.WHOLESALE_SIGN_IN: WholesaleSignInPage,
}


class PageObjectFactory:
    def __init__(self, page: Page) -> None:
        self.page = page

    def for_route(self, route: PublicRoute) -> BasePage:
        """Create the page object registered for a route's template."""
        return PAGE_OBJECT_TYPES[route.template](self.page)
