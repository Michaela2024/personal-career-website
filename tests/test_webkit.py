import pytest
from playwright.sync_api import sync_playwright, expect


@pytest.fixture
def webkit_page():
    with sync_playwright() as playwright:
        browser = playwright.webkit.launch(headless=False)
        page = browser.new_page()

        yield page

        browser.close()

@pytest.mark.parametrize("page_name", [
    "index.html",
    "about.html",
    "capabilities.html",
    "work.html",
    "ai-projects.html",
    "writing.html"
])
def test_webkit_page_load(webkit_page, page_name):
    response = webkit_page.goto(
        f"http://localhost:8000/{page_name}"
    )

    assert response.status == 200

    expect(webkit_page.locator("h1")).to_be_visible()

@pytest.mark.parametrize("page_name", [
    "index.html",
    "about.html",
    "capabilities.html",
    "work.html",
    "ai-projects.html",
    "writing.html"
])
@pytest.mark.parametrize("width, height", [
    (390, 844),
    (768, 1024),
    (1366, 768)
])
def test_webkit_responsive(webkit_page, page_name, width, height):

    webkit_page.set_viewport_size({
        "width": width,
        "height": height
    })

    webkit_page.goto(f"http://localhost:8000/{page_name}")

    document_width = webkit_page.evaluate(
        "document.documentElement.scrollWidth"
    )

    viewport_width = webkit_page.evaluate(
        "document.documentElement.clientWidth"
    )

    assert document_width <= viewport_width, (
        f"Horizontal overflow on {page_name} at {width}px. "
        f"Document width: {document_width}px. "
        f"Available width: {viewport_width}px."
    )

def test_webkit_mobile_navigation(webkit_page):
    webkit_page.set_viewport_size({
        "width": 390,
        "height": 844
    })

    webkit_page.goto("http://localhost:8000/index.html")

    menu_toggle = webkit_page.locator(".menu-toggle")
    navigation = webkit_page.locator("#main-navigation")

    expect(menu_toggle).to_be_visible()
    expect(navigation).to_be_hidden()

    menu_toggle.click()

    expect(navigation).to_be_visible()
    expect(menu_toggle).to_have_attribute("aria-expanded", "true")

    menu_toggle.click()

    expect(navigation).to_be_hidden()
    expect(menu_toggle).to_have_attribute("aria-expanded", "false")

@pytest.mark.parametrize("card_index", [0, 1, 2, 3, 4, 5])
def test_webkit_card_flip(webkit_page, card_index):
    webkit_page.goto("http://localhost:8000/capabilities.html")

    card = webkit_page.locator(".capability-card").nth(card_index)

    assert "is-flipped" not in card.get_attribute("class")

    card.locator(".card-flip").click()

    assert "is-flipped" in card.get_attribute("class")

    card.locator(".card-return").click()

    assert "is-flipped" not in card.get_attribute("class")

def test_webkit_skills_shortcut(webkit_page):
    webkit_page.goto("http://localhost:8000/capabilities.html")

    card = webkit_page.locator(".capability-card").nth(5)
    details = webkit_page.locator("#technical-skills")
    summary = details.locator("summary")

    assert details.evaluate("(element) => element.open") is False

    card.locator(".card-flip").click()
    card.locator('a[href="#technical-skills"]').click()

    assert details.evaluate("(element) => element.open") is True
    expect(summary).to_be_focused()

def test_webkit_gallery(webkit_page):
    webkit_page.goto("http://localhost:8000/work.html")

    gallery = webkit_page.locator(".story-gallery")
    summary = gallery.locator("summary")

    assert gallery.evaluate("(element) => element.open") is False

    summary.click()

    assert gallery.evaluate("(element) => element.open") is True

    summary.click()

    assert gallery.evaluate("(element) => element.open") is False

def test_webkit_newsletter(webkit_page):
    webkit_page.goto("http://localhost:8000/writing.html")

    editions = webkit_page.locator(".newsletter-edition")
    visible_editions = webkit_page.locator(".newsletter-edition:visible")
    counter = webkit_page.locator("#newsletter-count")
    load_more = webkit_page.locator("#load-more-editions")

    total_editions = editions.count()
    batch_size = 6
    expected_visible = min(batch_size, total_editions)

    assert total_editions > 0

    expect(visible_editions).to_have_count(expected_visible)
    expect(counter).to_have_text(
        f"Showing {expected_visible} of {total_editions} editions"
    )

    while expected_visible < total_editions:
        expect(load_more).to_be_visible()
        load_more.click()

        expected_visible = min(
            expected_visible + batch_size,
            total_editions
        )

        expect(visible_editions).to_have_count(expected_visible)
        expect(counter).to_have_text(
            f"Showing {expected_visible} of {total_editions} editions"
        )

def test_webkit_logo_animation(webkit_page):
    webkit_page.goto("http://localhost:8000/index.html")

    logo_grid = webkit_page.locator(".logo-grid")
    logo_toggle = webkit_page.locator(".logo-toggle")

    assert "is-paused" not in logo_grid.get_attribute("class")
    expect(logo_toggle).to_have_text("Pause animation")

    logo_toggle.click()

    assert "is-paused" in logo_grid.get_attribute("class")
    expect(logo_toggle).to_have_text("Resume animation")

    logo_toggle.click()

    assert "is-paused" not in logo_grid.get_attribute("class")
    expect(logo_toggle).to_have_text("Pause animation")