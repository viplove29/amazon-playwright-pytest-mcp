import pytest
from pages.amazon_home_page import AmazonHomePage

@pytest.mark.smoke
def test_amazon_search(page):
    home = AmazonHomePage(page)
    home.load()
    home.search_for_item("Playwright Book")
    page.wait_for_timeout(3000)
    assert "Playwright" in home.get_title() or "book" in home.get_title().lower()
