import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import os

# ✅ Kategoritë dhe URL-të përkatëse
CATEGORIES = {
    "Smartphone": "https://www.newegg.com/p/pl?d=smartphone",
    "Laptop": "https://www.newegg.com/p/pl?d=laptop",
    "Tablet": "https://www.newegg.com/p/pl?d=tablet",
    "Smartwatch": "https://www.newegg.com/p/pl?d=smartwatch",
    "E-reader": "https://www.newegg.com/p/pl?d=ereader",
    "USB": "https://www.newegg.com/p/pl?d=usb",
    "Computer Desktop": "https://www.newegg.com/p/pl?d=desktop+computer"
}

def init_driver():
    options = Options()
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--window-size=1920,1080")
    return webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

def clean_name(name):
    remove_words = ["REFURBISHED", "New!", "Open Box", "N/A"]
    for word in remove_words:
        name = name.replace(word, "")
    return name.strip()

def scrape_category(category, url, limit=100):
    driver = init_driver()
    print(f"🔍 Scraping: {category} — {url}")
    driver.get(url)
    time.sleep(5)

    results = []
    page = 1

    while len(results) < limit:
        items = driver.find_elements(By.CSS_SELECTOR, ".item-cell")
        print(f"📦 Page {page} - Found {len(items)} items")

        for item in items:
            if len(results) >= limit:
                break
            try:
                name = item.find_element(By.CSS_SELECTOR, ".item-title").text.strip()
                price = item.find_element(By.CSS_SELECTOR, ".price-current").text.strip().replace("\n", "")
                name = clean_name(name)

                results.append({
                    "Category": category,
                    "Name": name,
                    "Price": price
                })
            except:
                continue

        try:
            next_button = driver.find_element(By.CSS_SELECTOR, ".btn.btn-secondary.btn-mini.pagination-btn.next")
            if "disabled" in next_button.get_attribute("class"):
                break
            else:
                next_button.click()
                time.sleep(4)
                page += 1
        except:
            break

    driver.quit()
    print(f"✅ Total {len(results)} items scraped for category: {category}\n")
    return results

def main():
    all_data = []

    for category, url in CATEGORIES.items():
        data = scrape_category(category, url, limit=100)
        all_data.extend(data)

    os.makedirs("data", exist_ok=True)
    df = pd.DataFrame(all_data)
    df.to_csv("data/newegg_academic_products.csv", index=False)
    print("💾 Saved to: data/newegg_academic_products.csv ✅")

if __name__ == "__main__":
    main()
