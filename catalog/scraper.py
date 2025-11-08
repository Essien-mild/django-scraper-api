import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from . models import Site, Product
import logging

logger = logging.getLogger(__name__)

# Example default site configs
DEFAULT_SITE_CONFIG = {
    "site1": {
        "base_url": "https://books.toscrape.com/catalogue/category/books_1/index.html",
        "product_selector": "article.product_pod",
        "title_selector": "h3 a",
        "price_selector": "p.price_color",
        "image_selector": "div.image_container img",
    },
    "site2": {
        "base_url": "https://webscraper.io/test-sites/e-commerce/static/computers/laptops",
        "product_selector": "div.thumbnail",
        "title_selector": "a.title",
        "price_selector": "h4.price",
        "image_selector": "img.img-responsive",
    },
    "site3": {
        "base_url": "https://webscraper.io/test-sites/e-commerce/static/phones/touch",
        "product_selector": "div.thumbnail",
        "title_selector": "a.title",
        "price_selector": "h4.price",
        "image_selector": "img.img-responsive",
    },
    "site4": {
        "base_url": "https://books.toscrape.com/catalogue/category/books/travel_2/index.html",
        "product_selector": "article.product_pod",
        "title_selector": "h3 a",
        "price_selector": "p.price_color",
        "image_selector": "div.image_container img",
    },
}


HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; PriceAggregator/1.0; +https://example.com/bot)"
}

def fetch_page(url):
    resp = requests.get(url, headers=HEADERS, timeout=15)
    resp.raise_for_status()
    return resp.text

def scrape_site(site: Site, max_items=12):
   
    cfg = {
        "base_url": site.base_url,
        "product_selector": site.product_selector,
        "title_selector": site.title_selector,
        "price_selector": site.price_selector,
        "image_selector": site.image_selector,
    }

     
    default = DEFAULT_SITE_CONFIG.get(site.name.lower(), {})
    for k, v in default.items():
        if not cfg.get(k):
            cfg[k] = v

    if not cfg.get("product_selector"):
        logger.error("No product selector defined for site %s", site.name)
        return

    html = fetch_page(cfg["base_url"])
    soup = BeautifulSoup(html, "html.parser")
    product_nodes = soup.select(cfg["product_selector"])
    count = 0

    for node in product_nodes:
        if count >= max_items:
            break
        try:
            # Title
            title_node = node.select_one(cfg["title_selector"]) if cfg.get("title_selector") else None
            title = title_node.get_text(strip=True) if title_node else (node.get_text(strip=True)[:80] or "No title")

            # Price
            price_node = node.select_one(cfg["price_selector"]) if cfg.get("price_selector") else None
            price = price_node.get_text(strip=True) if price_node else "N/A"

            # Image
            img_node = node.select_one(cfg["image_selector"]) if cfg.get("image_selector") else None
            img_src = None
            if img_node:
                if img_node.has_attr("src"):
                    img_src = urljoin(cfg["base_url"], img_node["src"])
                elif img_node.has_attr("data-src"):
                    img_src = urljoin(cfg["base_url"], img_node["data-src"])
                elif img_node.name == "img" and img_node.get("src"):
                    img_src = urljoin(cfg["base_url"], img_node.get("src"))

            # Source product URL
            a_tag = node.find("a", href=True)
            source_url = urljoin(cfg["base_url"], a_tag["href"]) if a_tag else None

            # Save or update product
            Product.objects.create(
                site=site,
                title=title,
                price=price,
                image_url=img_src,
                source_product_url=source_url
            )
            count += 1
        except Exception as e:
            logger.exception("Failed parsing product node for site %s: %s", site.name, e)
            continue

    logger.info("Scraped %d products for site %s", count, site.name)
    return count

def run_all(max_items_per_site=12):
    """
    Scrape every Site object present in the DB. If no Site rows exist, create ones from defaults.
    """
    sites = list(Site.objects.all())
    if not sites:
        # create Site rows
        for name, cfg in DEFAULT_SITE_CONFIG.items():
            Site.objects.create(
                name=name,
                base_url=cfg["base_url"],
                product_selector=cfg["product_selector"],
                title_selector=cfg["title_selector"],
                price_selector=cfg["price_selector"],
                image_selector=cfg["image_selector"],
            )
        sites = list(Site.objects.all())

    total = 0
    for site in sites:
        total += scrape_site(site, max_items=max_items_per_site)
    return total
