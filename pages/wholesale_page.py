"""Read-only page objects for the public wholesale entry and access forms."""

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class WholesalePortalPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

    @property
    def heading(self) -> Locator:
        return self.page.get_by_role(
            "heading", name="Trade pricing for approved buyers", exact=True
        )

    def open(self) -> None:
        self.open_path("wholesale")


class WholesaleApplicationPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

    @property
    def application_title(self) -> Locator:
        return self.page.get_by_text("Apply for wholesale access", exact=True)

    @property
    def fields(self) -> Locator:
        return self.page.get_by_role("textbox")

    def open(self) -> None:
        self.open_path("wholesale/apply")


class WholesaleSignInPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

    @property
    def heading(self) -> Locator:
        return self.page.get_by_role(
            "heading", name="Trade pricing for approved buyers", exact=True
        )

    @property
    def email_field(self) -> Locator:
        return self.page.get_by_role("textbox", name="Email", exact=True)

    @property
    def password_field(self) -> Locator:
        return self.page.get_by_role("textbox", name="Password", exact=True)

    def open(self) -> None:
        self.open_path("wholesale/sign-in")
