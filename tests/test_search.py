import allure
from playwright.sync_api import expect

from data.search_data import SEARCH_DATA
from pages.products_page import ProductsPage


@allure.epic("Automation Exercise")
@allure.feature("Search")
class TestSearch:
    @allure.story("Search valid")
    @allure.title("Cari produk dengan kata kunci yang valid")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_search_with_valid_keyword(self, page):
        data = SEARCH_DATA["valid"]
        products_page = ProductsPage(page)
        products_page.open()
        products_page.search(data["keyword"])
        expect(products_page.searched_heading()).to_be_visible()
        names = [
            name.lower() for name in products_page.product_names().all_inner_texts()
        ]
        assert names, "Hasil pencarian tidak boleh kosong"
        assert all(
            data["expected_keyword"] in name for name in names
        ), f"Semua hasil harus mengandung '{data['expected_keyword']}', didapat: {names}"

    @allure.story("Search negatif")
    @allure.title("Cari produk dengan kata kunci yang tidak ada")
    @allure.severity(allure.severity_level.NORMAL)
    def test_search_with_unknown_keyword(self, page):
        data = SEARCH_DATA["no_result"]
        products_page = ProductsPage(page)
        products_page.open()
        products_page.search(data["keyword"])
        expect(products_page.searched_heading()).to_be_visible()
        expect(products_page.product_names()).to_have_count(0)
