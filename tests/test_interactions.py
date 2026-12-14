from selenium.webdriver.common.by import By
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.support import expected_conditions as EC

@pytest.mark.parametrize("card_index" , [0, 1, 2, 3, 4, 5])

def test_capability_card_flip(driver, card_index):
    driver.get("http://localhost:8000/capabilities.html")

    cards = driver.find_elements(By.CSS_SELECTOR, ".capability-card")
    card = cards[card_index]

    # Initial state
    assert "is-flipped" not in card.get_attribute("class")

    # Flip card
    flip_button = card.find_element(By.CSS_SELECTOR, ".card-flip")
    flip_button.click()

    assert "is-flipped" in card.get_attribute("class")

    # Return to front
    return_button = card.find_element(By.CSS_SELECTOR, ".card-return")
    WebDriverWait(
    driver,
    5,
    ignored_exceptions=(ElementClickInterceptedException,)
    ).until(lambda browser: return_button.click() is None)
    

    assert "is-flipped" not in card.get_attribute("class")

def test_technical_skills_expand(driver):
    driver.get("http://localhost:8000/capabilities.html")

    details = driver.find_element(By.ID, "technical-skills")
    summary = details.find_element(By.TAG_NAME, "summary")

    # Initial collapsed state
    assert details.get_property("open") is False

    # First click expands
    summary.click()
    assert details.get_property("open") is True

    # Second click collapses
    summary.click()
    assert details.get_property("open") is False

def test_technical_skills_shortcut(driver):
    driver.get("http://localhost:8000/capabilities.html")

    cards = driver.find_elements(By.CSS_SELECTOR, ".capability-card")
    card = cards[5]

    details = driver.find_element(By.ID, "technical-skills")
    summary = details.find_element(By.TAG_NAME, "summary")

    assert details.get_property("open") is False

    flip_button = card.find_element(By.CSS_SELECTOR, ".card-flip")
    flip_button.click()

    assert "is-flipped" in card.get_attribute("class")

    #locate shortcut in card
    skills_link = card.find_element(By.CSS_SELECTOR, 'a[href="#technical-skills"]')

    # 2. Click it, waiting for the flip animation to finish
    WebDriverWait(driver, 5).until(EC.element_to_be_clickable(skills_link))
    skills_link.click()

    # 3. The section should now be open
    assert details.get_property("open") is True

    # 4. Keyboard focus moves to the summary
    assert driver.switch_to.active_element == summary

def test_screenshot_gallery_expand(driver):
    driver.get("http://localhost:8000/work.html")

    gallery = driver.find_element(By.CSS_SELECTOR, ".story-gallery")
    summary = gallery.find_element(By.TAG_NAME, "summary")

    # Check initial collapsed state
    assert gallery.get_property("open") is False

    # Expand gallery
    summary.click()
    assert gallery.get_property("open") is True

    # Collapse gallery
    summary.click()
    assert gallery.get_property("open") is False

def test_newsletter_archive(driver):
    driver.get("http://localhost:8000/writing.html")

    articles = driver.find_elements(
        By.CSS_SELECTOR, "#newsletter-list article"
    )
    editions = driver.find_elements(
        By.CSS_SELECTOR, "#newsletter-list .newsletter-edition"
    )
    counter = driver.find_element(By.ID, "newsletter-count")
    load_more = driver.find_element(By.ID, "load-more-editions")

    total_editions = len(articles)
    batch_size = 6
    expected_visible = min(batch_size, total_editions)

    # Verify archive structure
    assert total_editions > 0
    assert len(editions) == total_editions, (
        "One or more articles are missing the newsletter-edition class"
    )

    # Verify initial visibility
    visible_count = sum(
        edition.is_displayed() for edition in editions
    )

    assert visible_count == expected_visible

    assert counter.text == (
        f"Showing {expected_visible} of {total_editions} editions"
    )

    # Verify initial button visibility
    assert load_more.is_displayed() == (
        expected_visible < total_editions
    )

    # Verify each additional batch
    while expected_visible < total_editions:
        load_more.click()

        expected_visible = min(
            expected_visible + batch_size,
            total_editions
        )

        visible_count = sum(
            edition.is_displayed() for edition in editions
        )

        assert visible_count == expected_visible

        assert counter.text == (
            f"Showing {expected_visible} of {total_editions} editions"
        )

        assert load_more.is_displayed() == (
            expected_visible < total_editions
        )

    # Verify fully expanded archive
    assert all(edition.is_displayed() for edition in editions)
    assert not load_more.is_displayed()

def test_logo_animation_controls(driver):
    driver.get("http://localhost:8000/index.html")

    logo_grid = driver.find_element(By.CSS_SELECTOR, ".logo-grid")
    logo_toggle = driver.find_element(By.CSS_SELECTOR, ".logo-toggle")

    assert "is-paused" not in logo_grid.get_attribute("class")
    assert logo_toggle.text == "Pause animation"

    # Pause animation
    logo_toggle.click()

    # Assert that the paused class is present
    assert "is-paused" in logo_grid.get_attribute("class")

    # Assert that the button text is "Resume animation"
    assert logo_toggle.text == "Resume animation"

    # Resume animation
    logo_toggle.click()

    # Assert that the paused class is absent
    assert "is-paused" not in logo_grid.get_attribute("class")

    # Assert that the button text is "Pause animation"
    assert logo_toggle.text == "Pause animation"


def test_featured_stories_visible(driver):
    driver.get("http://localhost:8000/work.html")

    stories = driver.find_elements(
        By.CSS_SELECTOR, ".success-story"
    )

    assert len(stories) == 3

    for story in stories:
        narrative = story.find_element(
            By.CSS_SELECTOR, ".story-narrative"
        )

        assert narrative.is_displayed()
        assert not narrative.find_elements(
            By.TAG_NAME, "details"
        )


def test_career_highlights_initial_state(driver):
    driver.get("http://localhost:8000/work.html")

    narratives = driver.find_elements(
        By.CSS_SELECTOR, ".career-highlight .story-details"
    )

    assert len(narratives) == 4

    for narrative in narratives:
        assert narrative.get_property("open") is False


@pytest.mark.parametrize("story_id", [
    "pebblepad-team",
    "nice-transformation",
    "taylor-francis-portfolio",
    "mindtools-subscription-growth"
])
def test_career_highlight_expand(driver, story_id):
    driver.get("http://localhost:8000/work.html")

    story = driver.find_element(By.ID, story_id)
    details = story.find_element(
        By.CSS_SELECTOR, ".story-details"
    )
    summary = details.find_element(By.TAG_NAME, "summary")

    # Initial collapsed state
    assert details.get_property("open") is False

    # Expand narrative
    summary.click()
    assert details.get_property("open") is True

    # Collapse narrative
    summary.click()
    assert details.get_property("open") is False


def test_career_highlights_independent_expansion(driver):
    driver.get("http://localhost:8000/work.html")

    narratives = driver.find_elements(
        By.CSS_SELECTOR, ".career-highlight .story-details"
    )

    assert len(narratives) == 4

    # Expand all four narratives
    for narrative in narratives:
        summary = narrative.find_element(By.TAG_NAME, "summary")
        summary.click()

    # Verify that all four remain open
    for narrative in narratives:
        assert narrative.get_property("open") is True

    # Collapse the first narrative
    narratives[0].find_element(By.TAG_NAME, "summary").click()

    assert narratives[0].get_property("open") is False

    # Verify that the other narratives remain open
    for narrative in narratives[1:]:
        assert narrative.get_property("open") is True
