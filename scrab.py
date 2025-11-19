from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time, random

def fetch_glassdoor_jobs(query="Software Engineer", location="Casablanca", max_results=5):
    options = EdgeOptions()
    # DO NOT USE HEADLESS FOR GLASSDOOR — WILL TRIGGER BLOCK
    options.add_argument("--disable-gpu")
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64)")

    driver = webdriver.Edge(
        service=EdgeService("msedgedriver.exe"),
        options=options
    )

    q = query.replace(" ", "%20")
    loc = location.replace(" ", "%20")
    url = f"https://www.glassdoor.com/Job/casablanca-greater-casablanca-junior-software-jobs-SRCH_IL.0,29_IC3935929_KO30,45.htm"

    driver.get(url)
    print("👉 Please login to Glassdoor if requested!")
    input("Press ENTER when page is ready...")

    results = []
    wait = WebDriverWait(driver, 20)

    jobs = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "li.react-job-listing")))
    
    for i, job in enumerate(jobs):
        if i >= max_results:
            break

        ActionChains(driver).move_to_element(job).click(job).perform()
        time.sleep(random.uniform(3, 6))

        try:
            title = job.find_element(By.CSS_SELECTOR, "a.jobLink span").text
        except:
            title = "N/A"

        try:
            company = job.find_element(By.CSS_SELECTOR, "span.css-19j5rzm").text
        except:
            company = "N/A"

        try:
            location_el = job.find_element(By.CSS_SELECTOR, "div.d-flex span").text
        except:
            location_el = "N/A"

        try:
            # click job card loads description panel
            wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.job-description")))
            desc = driver.find_element(By.CSS_SELECTOR, "div.job-description").text
        except:
            desc = "Blocked / Login required"

        results.append({
            "title": title,
            "company": company,
            "location": location_el,
            "description": desc
        })

    driver.quit()
    return results


if __name__ == "__main__":
    jobs = fetch_glassdoor_jobs(max_results=3)
    for j in jobs:
        print("\n===========================\n")
        print("Title:", j["title"])
        print("Company:", j["company"])
        print("Location:", j["location"])
        print("Description:", j["description"][:400], "...")  # Preview
