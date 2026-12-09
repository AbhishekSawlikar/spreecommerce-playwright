"""Public storefront routes, grouped by the page template they exercise.

The product, category, collection, and seller routes are derived from the
storefront sitemap for the US English locale. Add new discoverable URLs to the
matching template tuple so the regression suite covers them automatically.
"""

from dataclasses import dataclass
from enum import Enum


class PageTemplate(str, Enum):
    HOME = "home"
    PRODUCT_CATALOG = "product-catalog"
    PRODUCT_DETAIL = "product-detail"
    CATEGORY = "category"
    COLLECTION_INDEX = "collection-index"
    COLLECTION_DETAIL = "collection-detail"
    SELLER_INDEX = "seller-index"
    SELLER_DETAIL = "seller-detail"
    POLICY_DOCUMENT = "policy-document"
    WHOLESALE_PORTAL = "wholesale-portal"
    WHOLESALE_APPLICATION = "wholesale-application"
    WHOLESALE_SIGN_IN = "wholesale-sign-in"


@dataclass(frozen=True)
class PublicRoute:
    path: str
    template: PageTemplate


ROUTES_BY_TEMPLATE: dict[PageTemplate, tuple[str, ...]] = {
    PageTemplate.HOME: ("/",),
    PageTemplate.PRODUCT_CATALOG: ("/products",),
    PageTemplate.PRODUCT_DETAIL: (
        "/products/2-slice-toaster",
        "/products/4-slice-toaster",
        "/products/air-purifier-compact",
        "/products/air-purifier-pro",
        "/products/air-purifier-tower",
        "/products/automatic-curling-wand",
        "/products/automatic-espresso-machine",
        "/products/automatic-pet-feeder",
        "/products/bagless-upright-vacuum",
        "/products/beard-trimmer-3000",
        "/products/beard-trimmer-7000",
        "/products/ceramic-hair-straightener",
        "/products/ceramic-space-heater",
        "/products/compact-sleeve-board",
        "/products/conical-burr-grinder",
        "/products/cordless-hair-clipper-pro",
        "/products/cordless-stick-vacuum-18v",
        "/products/cordless-stick-vacuum-25v",
        "/products/dehumidifier",
        "/products/descaling-solution-2-pack",
        "/products/desk-fan",
        "/products/diffuser-concentrator-set",
        "/products/digital-air-fryer-4l",
        "/products/digital-air-fryer-6l",
        "/products/drip-coffee-maker",
        "/products/dual-basket-air-fryer",
        "/products/electric-kettle-1-7l",
        "/products/espresso-barista-kit",
        "/products/food-processor-3l",
        "/products/glass-pour-over-set",
        "/products/handheld-garment-steamer",
        "/products/heated-clothes-airer",
        "/products/heated-rollers-set",
        "/products/hepa-replacement-filter",
        "/products/high-speed-blender",
        "/products/hot-air-styling-brush",
        "/products/humidifier-filter-cartridge-pack",
        "/products/ionic-hair-dryer",
        "/products/ironing-board",
        "/products/low-noise-pet-hair-dryer",
        "/products/milk-frother-heater",
        "/products/multi-cooker",
        "/products/multigroom-kit",
        "/products/nose-ear-trimmer",
        "/products/oil-filled-radiator",
        "/products/pedestal-fan",
        "/products/personal-blender",
        "/products/pet-grooming-vacuum-kit",
        "/products/pet-water-fountain",
        "/products/professional-garment-steamer",
        "/products/rechargeable-fabric-shaver",
        "/products/rice-cooker",
        "/products/robot-vacuum",
        "/products/robot-vacuum-maintenance-kit",
        "/products/robot-vacuum-pro",
        "/products/rotary-shaver-5000",
        "/products/rotary-shaver-9000",
        "/products/semi-automatic-espresso-machine",
        "/products/shaver-cleaning-station",
        "/products/slow-juicer",
        "/products/smart-humidifier-4l",
        "/products/stand-mixer",
        "/products/steam-generator-iron",
        "/products/steam-iron",
        "/products/temperature-control-kettle",
        "/products/the-spree-commerce-handbook",
        "/products/tower-fan",
        "/products/travel-grooming-case",
        "/products/travel-hair-dryer",
        "/products/ultrasonic-humidifier-2l",
    ),
    PageTemplate.CATEGORY: (
        "/c/air-and-climate/air-purifiers",
        "/c/air-and-climate/air-purifiers/replacement-filters",
        "/c/air-and-climate/dehumidifiers",
        "/c/air-and-climate/fans",
        "/c/air-and-climate/heaters",
        "/c/air-and-climate/humidifiers",
        "/c/air-and-climate/humidifiers/filters-and-cartridges",
        "/c/floor-care/cordless-vacuums",
        "/c/floor-care/robot-vacuums",
        "/c/floor-care/robot-vacuums/robot-vacuum-accessories",
        "/c/floor-care/upright-vacuums",
        "/c/garment-care/handheld-steamers",
        "/c/garment-care/ironing-boards",
        "/c/garment-care/irons",
        "/c/garment-care/laundry-care",
        "/c/garment-care/steam-generators",
        "/c/kitchen/air-fryers",
        "/c/kitchen/blenders",
        "/c/kitchen/coffee-machines",
        "/c/kitchen/coffee-machines/coffee-accessories",
        "/c/kitchen/food-processors",
        "/c/kitchen/juicers",
        "/c/kitchen/kettles",
        "/c/kitchen/rice-and-multi-cookers",
        "/c/kitchen/stand-mixers",
        "/c/kitchen/toasters",
        "/c/personal-care/curling-and-styling",
        "/c/personal-care/electric-shavers",
        "/c/personal-care/electric-shavers/shaver-accessories",
        "/c/personal-care/hair-dryers",
        "/c/personal-care/hair-dryers/hair-dryer-attachments",
        "/c/personal-care/hair-straighteners",
        "/c/personal-care/trimmers",
        "/c/pet-care/feeding-and-water",
        "/c/pet-care/pet-grooming",
        "/c/air-and-climate",
        "/c/floor-care",
        "/c/garment-care",
        "/c/kitchen",
        "/c/personal-care",
        "/c/pet-care",
    ),
    PageTemplate.COLLECTION_INDEX: ("/collections",),
    PageTemplate.COLLECTION_DETAIL: (
        "/collections/best-sellers",
        "/collections/new-arrivals",
        "/collections/on-sale",
    ),
    PageTemplate.SELLER_INDEX: ("/sellers",),
    PageTemplate.SELLER_DETAIL: (
        "/sellers/clearhaven-filters-parts",
        "/sellers/coldbrook-climate",
        "/sellers/crema-lane-coffee-co",
        "/sellers/fernwood-kitchen",
        "/sellers/fetchwell-pet-co",
        "/sellers/harbor-blade",
        "/sellers/linden-press",
        "/sellers/maple-row-beauty",
    ),
    PageTemplate.POLICY_DOCUMENT: (
        "/policies/privacy-policy",
        "/policies/returns-policy",
        "/policies/shipping-policy",
        "/policies/terms-of-service",
    ),
    PageTemplate.WHOLESALE_PORTAL: ("/wholesale",),
    PageTemplate.WHOLESALE_APPLICATION: ("/wholesale/apply",),
    PageTemplate.WHOLESALE_SIGN_IN: ("/wholesale/sign-in",),
}

PUBLIC_ROUTES = tuple(
    PublicRoute(path=path, template=template)
    for template, paths in ROUTES_BY_TEMPLATE.items()
    for path in paths
)
