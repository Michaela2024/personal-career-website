from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest

@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    yield browser
    browser.quit()

