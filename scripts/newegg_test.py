import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

URL = "https://www.newegg.com/p/pl?d=smartphone"

def init_driver():
    options = Options()
    # options.add_argument("--headless")  # shfaq dritaren për të shmangur bllokimin
    options.add_argument("--disable-blink-features=AutomationControlled")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    return driver

def scrape_smartphones(limit=10):
    driver = init_driver()
    driver.get(URL)
    time.sleep(5)  # prit të ngarkohet faqja

    products = driver.find_elements(By.CSS_SELECTOR, ".item-cell")[:limit]
    if not products:
        print("❌ No products found on Newegg smartphone page.")
        driver.quit()
        return

    print(f"\n📱 Found {len(products)} smartphone products:\n")
    for idx, p in enumerate(products, 1):
        try:
            name = p.find_element(By.CSS_SELECTOR, ".item-title").text
            price = p.find_element(By.CSS_SELECTOR, ".price-current").text.replace("\n", "")
            print(f"{idx}. {name} — {price} — Category: Smartphone")
        except Exception as e:
            print(f"{idx}. Error reading product: {e}")

    driver.quit()

if __name__ == "__main__":
    scrape_smartphones()
