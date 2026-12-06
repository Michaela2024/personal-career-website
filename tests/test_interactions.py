from selenium.webdriver.common.by import By
import pytest

@pytest.mark.parametrize("card_index" , [0, 1, 2, 3, 4, 5])
   
def test_capability_card_flip(driver, card_index):
    driver.get("http://localhost:8000/capabilities.html")
    cards = driver.find_elements(By.CSS_SELECTOR, ".capability-card")
    card = cards [card_index]
    card_classes = card.get_attribute("class")
    assert "is-flipped" not in card_classes
    flip_button = card.find_element(By.CSS_SELECTOR, ".card-flip")
    flip_button.click()
    card_classes = card.get.attribute("class")
    assert "is-flipped" in card_classes
    return_button = card.find_element(By.CSS_SELECTOR, ".card-return")
    assert "is-flipped" in card_classes
    return_button.click()
    card_classes = card.get.attribute("class")
    assert "is-flipped" not in card_classes
