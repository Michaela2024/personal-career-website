from selenium import webdriver
from selenium.webdriver.common.by import By

def test_homepage_title():

    driver = webdriver.Chrome()

    try:
        driver.get("http://localhost:8000")
        assert driver.title == "Michaela Heigl | Product Leadership"

    finally:
         driver.quit()

def test_homepage_heading():
    driver=webdriver.Chrome()

    try:
        driver.get("http://localhost:8000")
        heading = driver.find_element(By.TAG_NAME, "h1")
        assert "Building better products." in heading.text

    finally:
        driver.quit()
