import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

# ✅ Kategoritë dhe URL përkatëse
CATEGORIES = {
    "Smartphone": "https://www.newegg.com/p/pl?d=smartphone",
    "Laptop": "https://www.newegg.com/p/pl?d=laptop",
    "Tablet": "https://www.newegg.com/p/pl?d=tablet",
    "Smartwatch": "https://www.newegg.com/p/pl?d=smartwatch",
    "E-reader": "https://www.newegg.com/p/pl?d=ereader"
}

def init_driver():
    options = Options()
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--start-maximized")
    return webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

def scrape_category(category, url, limit=10):
    driver = init_driver()
    print(f"\n🔍 Scraping {category}...\n➡️ {url}")
    driver.get(url)
    time.sleep(5)

    products = driver.find_elements(By.CSS_SELECTOR, ".item-cell")[:limit]
    if not products:
        print(f"❌ No products found for {category}.")
        driver.quit()
        return

    print(f"✅ {len(products)} {category} items found:\n")
    for idx, p in enumerate(products, 1):
        try:
            name = p.find_element(By.CSS_SELECTOR, ".item-title").text.strip()
            price = p.find_element(By.CSS_SELECTOR, ".price-current").text.strip().replace("\n", "")
            print(f"{idx}. {name} — {price} — Category: {category}")
        except Exception as e:
            print(f"{idx}. ⚠️ Error: {e}")

    driver.quit()

def main():
    for category, url in CATEGORIES.items():
        scrape_category(category, url, limit=10)

if __name__ == "__main__":
    main()
