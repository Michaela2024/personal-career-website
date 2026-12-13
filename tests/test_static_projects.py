from playwright.sync_api import sync_playwright


def test_projects_visible_without_javascript():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()

        try:
            context = browser.new_context(
                java_script_enabled=False
            )

            page = context.new_page()
            page.goto(
                "http://127.0.0.1:8000/ai-projects.html"
            )

            cards = page.locator("article.ai-project")

            assert cards.count() == 10

            for card in cards.all():
                assert card.is_visible()

        finally:
            browser.close()