import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


@pytest.mark.parametrize("page", [
    "index.html",
    "about.html",
    "capabilities.html",
    "work.html",
    "ai-projects.html",
    "writing.html"
])
def test_images_load(driver, page):
    driver.get(f"http://localhost:8000/{page}")

    # Expand all collapsed details sections
    details_elements = driver.find_elements(By.TAG_NAME, "details")

    for details in details_elements:
        driver.execute_script("arguments[0].open = true;", details)

    # Retrieve all images
    images = driver.find_elements(By.TAG_NAME, "img")

    print(f"{page}: {len(images)} images found")

    for image in images:
        src = image.get_attribute("src")

        # Scroll the image into view
        driver.execute_script("arguments[0].scrollIntoView();", image)

        # Wait for the image to finish loading
        WebDriverWait(driver, 10).until(
            lambda browser: image.get_property("complete"),
            message=f"Image loading timed out: {src}"
        )

        # Retrieve image properties
        is_complete = image.get_property("complete")
        natural_width = image.get_property("naturalWidth")

        # Validate image loading
        assert is_complete is True, f"Image not loaded on {page}: {src}"
        assert natural_width > 0, f"Broken image on {page}: {src}"

        print(f"Image loaded: {src}")