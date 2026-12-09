
from selenium.webdriver.common.by import By
import pytest


def test_homepage_title(driver):
    driver.get("http://localhost:8000")
    assert driver.title == "Michaela Heigl | Senior SaaS Product Leader"

def test_homepage_heading(driver):
    driver.get("http://localhost:8000")
    heading = driver.find_element(By.TAG_NAME, "h1")
    assert "Building better products." in heading.text

@pytest.mark.parametrize(
    "link_text, expected_page",
     [
            ("About", "about.html"),
            ("Capabilities", "capabilities.html"),
            ("Selected Work", "work.html"),
            ("Technical & AI Portfolio", "ai-projects.html"),
            ("Writing", "writing.html"),
        ]
)

def test_about_navigation(driver, link_text, expected_page):
    driver.get("http://localhost:8000")
    nav_link = driver.find_element(By.LINK_TEXT, link_text)
    nav_link.click()
    assert driver.current_url.endswith(expected_page)
    nav_link = driver.find_element(By.LINK_TEXT, link_text)
    aria_current=nav_link.get_attribute("aria-current")
    assert aria_current == "page"

def test_homepage_portrait(driver):
    driver.get("http://localhost:8000")
    portrait = driver.find_element(By.CSS_SELECTOR, ".hero-image img")
    is_complete = portrait.get_property("complete")
    natural_width = portrait.get_property("naturalWidth")
    assert is_complete is True
    assert natural_width > 0

def test_portfolio_title(driver):
    driver.get("http://localhost:8000/ai-projects.html")
    assert driver.title == "Technical & AI Portfolio | Michaela Heigl"


def test_portfolio_project_cards(driver):
    driver.get("http://localhost:8000/ai-projects.html")
    cards = driver.find_elements(By.CSS_SELECTOR, ".ai-project")
    assert len(cards) == 10
    assert cards[0].find_element(By.TAG_NAME, "h3").text == "Personal Career Website"

