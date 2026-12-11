import pytest
from selenium.webdriver.common.by import By

@pytest.mark.parametrize("page", [
    "index.html",
    "about.html",
    "capabilities.html",
    "work.html",
    "ai-projects.html",
    "writing.html"
])

@pytest.mark.parametrize(
    "width, height",
    [
        (320, 568),
        (390, 844),
        (430, 932),
        (768, 1024),
        (1024, 768),
        (1366, 768),
        (1920, 1080)
    ]
)

def test_viewport_dimensions(driver, width, height, page):
    driver.execute_cdp_cmd(
        "Emulation.setDeviceMetricsOverride",
        {
            "width": width,
            "height": height,
            "deviceScaleFactor": 1,
            "mobile": False
        }
    )
    driver.get(F"http://localhost:8000/{page}")

    viewport_width = driver.execute_script("return window.innerWidth")
    viewport_height = driver.execute_script("return window.innerHeight")
    document_width = driver.execute_script("return document.documentElement.scrollWidth")
    viewport_document_width = driver.execute_script("return document.documentElement.clientWidth")

    assert viewport_width == width
    assert viewport_height == height
    if document_width > viewport_document_width:
        overflowing_elements = driver.execute_script("""
            return Array.from(document.querySelectorAll("*"))
                .filter(element =>
                    element.getBoundingClientRect().right >
                    document.documentElement.clientWidth
                )
                .map(element => ({
                    tag: element.tagName,
                    class: element.className,
                    width: element.getBoundingClientRect().width
                }));
        """)

        print(overflowing_elements)

    assert document_width <= viewport_document_width, (
        f"Horizontal overflow on {page} at {width}px. "
        f"Document width: {document_width}px. "
        f"Available width: {viewport_document_width}px. "
        f"Overflowing elements: {overflowing_elements}"
    )

def test_mobile_navigation_visibility(driver):
    driver.execute_cdp_cmd(
            "Emulation.setDeviceMetricsOverride",
            {
                "width": 390,
                "height": 844,
                "deviceScaleFactor": 1,
                "mobile": False
            }
    )
    driver.get("http://localhost:8000")

    menu_toggle = driver.find_element(By.CSS_SELECTOR, ".menu-toggle")
    navigation = driver.find_element(By.ID, "main-navigation")

    # Initial state
    menu_state = menu_toggle.get_attribute("aria-expanded")

    assert menu_toggle.is_displayed()
    assert not navigation.is_displayed()
    assert menu_state == "false"

    # Open navigation
    menu_toggle.click()
    menu_state = menu_toggle.get_attribute("aria-expanded")

    assert navigation.is_displayed()
    assert menu_state == "true"

    # Close navigation
    menu_toggle.click()
    menu_state = menu_toggle.get_attribute("aria-expanded")

    assert not navigation.is_displayed()
    assert menu_state == "false"

@pytest.mark.parametrize("link_text, expected_page", [
    ("About", "about.html"),
    ("Capabilities", "capabilities.html"),
    ("Selected Work", "work.html"),
    ("Technical & AI Portfolio", "ai-projects.html"),
    ("Writing", "writing.html")
])
def test_mobile_navigation_links(driver, link_text, expected_page):
    driver.execute_cdp_cmd(
        "Emulation.setDeviceMetricsOverride",
        {
            "width": 390,
            "height": 844,
            "deviceScaleFactor": 1,
            "mobile": False
        }
    )

    driver.get("http://localhost:8000")

    menu_toggle = driver.find_element(By.CSS_SELECTOR, ".menu-toggle")
    menu_toggle.click()

    navigation = driver.find_element(By.ID, "main-navigation")
    link = navigation.find_element(By.LINK_TEXT, link_text)

    assert link.is_displayed()

    link.click()

    assert driver.current_url.endswith(expected_page)


@pytest.mark.parametrize("width, height", [
    (1200, 800),
    (900, 800),
    (599, 844),
    (390, 844)
])
def test_share_button_header_layout(driver, width, height):
    driver.execute_cdp_cmd(
        "Emulation.setDeviceMetricsOverride",
        {
            "width": width,
            "height": height,
            "deviceScaleFactor": 1,
            "mobile": False
        }
    )

    driver.get("http://localhost:8000/index.html")

    share_button = driver.find_element(By.ID, "share-button")
    menu_toggle = driver.find_element(By.CSS_SELECTOR, ".menu-toggle")
    navigation = driver.find_element(By.ID, "main-navigation")

    assert share_button.is_displayed()

    share_position = driver.execute_script(
        "return arguments[0].getBoundingClientRect()",
        share_button
    )

    if width <= 900:
        menu_position = driver.execute_script(
            "return arguments[0].getBoundingClientRect()",
            menu_toggle
        )

        assert menu_toggle.is_displayed()
        assert not navigation.is_displayed()

        share_center = share_position["top"] + share_position["height"] / 2
        menu_center = menu_position["top"] + menu_position["height"] / 2

        assert abs(share_center - menu_center) < 2, (
            f"Share and Menu are not vertically aligned at {width}px. "
            f"Share centre: {share_center}, Menu centre: {menu_center}"
        )

    else:
        assert navigation.is_displayed()
        assert share_position["left"] >= driver.execute_script(
            "return arguments[0].getBoundingClientRect().right",
         navigation
        )


@pytest.mark.parametrize("width, height", [
    (320, 568),
    (390, 844),
    (430, 932),
    (768, 1024),
    (1024, 768),
    (1366, 768),
    (1920, 1080)
])
def test_selected_work_expanded_layout(driver, width, height):
    driver.execute_cdp_cmd(
        "Emulation.setDeviceMetricsOverride",
        {
            "width": width,
            "height": height,
            "deviceScaleFactor": 1,
            "mobile": False
        }
    )

    driver.get("http://localhost:8000/work.html")

    # Locate all expandable sections
    sections = driver.find_elements(
        By.CSS_SELECTOR, "details"
    )

    # Four career narratives and one screenshot gallery
    assert len(sections) == 5

    # Expand all sections
    for section in sections:
        if not section.get_property("open"):
            section.find_element(By.TAG_NAME, "summary").click()

    # Verify all sections are open
    for section in sections:
        assert section.get_property("open") is True

    # Check for horizontal overflow
    document_width = driver.execute_script(
        "return document.documentElement.scrollWidth"
    )
    available_width = driver.execute_script(
        "return document.documentElement.clientWidth"
    )

    assert document_width <= available_width, (
        f"Horizontal overflow on expanded Selected Work "
        f"at {width}px. Document width: {document_width}px. "
        f"Available width: {available_width}px."
    )