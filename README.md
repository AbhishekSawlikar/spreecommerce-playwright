# SpreeCommerce Playwright UI Framework

A Python, Playwright, and pytest UI test framework for the Spree demo storefront at
`https://demo.spreecommerce.org/us/en`, using the supplied affiliate URL by default.

## Setup

Use Python 3.10 or newer:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
python -m playwright install chromium
```

## Run tests

```powershell
pytest
```

The full suite includes data-driven regression checks for all 120 US English
routes listed in the storefront sitemap, six additional category hubs and four
policy links found in site navigation/footer, plus wholesale portal, application,
and sign-in pages (133 routes total). It covers homepage, catalog, product
detail, category, collection, seller, policy, and wholesale templates. Form
pages are only opened and inspected; tests never submit a form, sign in, add
products to the cart, or place orders. The sitemap advertises other locales too;
the registry currently targets US English, matching the supplied URL.

Run just the short homepage/catalog/search checks:

```powershell
pytest -m smoke
```

Run only the full public-route regression matrix:

```powershell
pytest -m regression
```

Tests run against Chromium in headless mode by default. To use another compatible
storefront environment, set `BASE_URL` before running pytest:

```powershell
$env:BASE_URL = "https://demo.spreecommerce.org/us/en"
pytest
```

`PLAYWRIGHT_TIMEOUT_MS` controls the default locator timeout (in milliseconds);
it defaults to `10000`.

## Project layout

```text
config/                 Environment-backed test settings
pages/                  Base page, shared components, page objects, and route registry
tests/                  pytest fixtures, smoke checks, and data-driven regressions
pyproject.toml           Dependencies and pytest configuration
```

The route registry in `pages/route_registry.py` groups US English sitemap and
navigation paths by page template. When a public URL appears in the sitemap, add it to the matching
`PageTemplate` tuple; a route without a page template will fail the registry
unit test. For a new template, add a page object in `pages/`, a `PageTemplate`
entry and route group, then add its locator-based assertions to
`tests/test_public_routes.py`. Prefer accessible roles and labels. Keep checks
read-only, especially on account and checkout flows.
