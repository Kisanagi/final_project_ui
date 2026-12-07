import allure

from locators.search_locator import SearchLocator
from utils.config import URL_PROD


class ProductsPage:
    def __init__(self, page):
        self.page = page

    @allure.step("Buka halaman produk")
    def open(self):
        self.page.goto(f"{URL_PROD}/products")

    @allure.step("Cari produk dengan kata kunci {keyword}")
    def search(self, keyword):
        self.page.locator(SearchLocator.SEARCH_INPUT).fill(keyword)
        self.page.locator(SearchLocator.SEARCH_BUTTON).click()

    def searched_heading(self):
        return self.page.get_by_role("heading", name=SearchLocator.SEARCHED_HEADING)

    def product_names(self):
        return self.page.locator(SearchLocator.PRODUCT_NAME)
