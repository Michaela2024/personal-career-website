from selenium.webdriver.common.by import By
import requests
import pytest
from urllib.parse import urlparse
from bs4 import BeautifulSoup

@pytest.mark.parametrize ("page",
    [
    ("index.html"),
    ("about.html"),
    ("capabilities.html"),
    ("work.html"),
    ("ai-projects.html"),
    ("writing.html"),
    ]
)                       

def test_internal_links(driver, page):
    driver.get(f"http://localhost:8000/{page}")
    links = driver.find_elements(By.TAG_NAME, "a")

    for link in links:
        href = link.get_attribute("href")

        if href and href.startswith("http://localhost:8000/"):
            print("Internal:", href)
            response = requests.get(href, timeout=10)
            print(response.status_code)
            assert response.status_code == 200, f"Broken link: {href}, status [response.status_code]"

            parsed_url = urlparse(href)
            fragment = parsed_url.fragment

            if fragment:
                print("Anchor:", fragment)
                soup = BeautifulSoup(response.text, "html.parser")
                element = soup.find(id=fragment)
                assert element is not None, f"Broken anchor: {href}"


        elif href and href.startswith("mailto:"):
            print("Email:", href)
            assert href == "mailto:michaela.heigl@outlook.com", f"Incorrect email on {page}: {href}"

        elif href and href.startswith(("http://", "https://")):
            print("External:", href)
            response = requests.get(href, timeout=10)

            if response.status_code == 999:
                print("Manual verification required:", href)
            else:
                assert response.status_code == 200, f"Broken link: {href}, status: {response.status_code}"

        else:
                    print("Other:", href)