from abc import ABC, abstractmethod
from dataclasses import dataclass

@dataclass
class Product:
    url: str
    name: str
    price: float
    currency: str = "EUR"

class BaseScraper(ABC):

    @abstractmethod
    def get_product(self, url: str) -> Product:
        """Fetch price for a single product URL."""
        pass

    @abstractmethod
    def discover_products(self, category_url: str) -> list[str]:
        """Return all product URLs found in a category page."""
        pass
