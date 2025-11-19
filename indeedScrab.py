from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from selenium.webdriver.common.action_chains import ActionChains
import random, time




def fetch_indeed_jobs(query="software engineer", location="Casablanca", max_results=10, headless=True):
    options = EdgeOptions()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64)")

    driver = webdriver.Edge(
        service = EdgeService("msedgedriver.exe"),
        options=options
    )

    try:
        q = query.replace(" ", "+")
        loc = location.replace(" ", "+")
        url = f"https://ma.indeed.com/jobs?q={q}&l={loc}"
        driver.get(url)

        WebDriverWait(driver, 15).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.job_seen_beacon"))
        )

        cards = driver.find_elements(By.CSS_SELECTOR, "div.job_seen_beacon")

        results = []
        for i, c in enumerate(cards):
            if i >= max_results:
                break

            try:
                title = c.find_element(By.CSS_SELECTOR, "h2.jobTitle").text
            except:
                title = "N/A"

            try:
                company = c.find_element(By.CSS_SELECTOR, ".companyName").text
            except:
                company = "N/A"

            try:
                location_el = c.find_element(By.CSS_SELECTOR, ".companyLocation").text
            except:
                location_el = "N/A"

            try:
                link = c.find_element(By.TAG_NAME, "a").get_attribute("href")
            except:
                link = "N/A"

            results.append({
                "title": title,
                "company": company,
                "location": location_el,
                "url": link,
                "description": "N/A"  # Description disabled for stability
            })

        return results

    finally:
        driver.quit()



if __name__ == "__main__":
    jobs = fetch_indeed_jobs(max_results=3, headless=True)
    options = EdgeOptions()
    driver = webdriver.Edge(
        service = EdgeService("msedgedriver.exe"),
        options=options
    )
    for j in jobs:
        driver.get(j["url"])
        time.sleep(10)
        ActionChains(driver).scroll_by_amount(0, random.randint(300,900)).perform()
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div#jobDescriptionText"))
        )
        time.sleep(1)
        description = driver.find_element(By.CSS_SELECTOR, "div#jobDescriptionText").text
        print(f"Title: {j['title']}")
        print(f"Company: {j['company']}")
        print(f"Location: {j['location']}")
        print(f"URL: {j['url']}")
        print(f"Description: {description}")  # Print first 200 chars
