from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import csv
import time

# Set up headless Chrome
options = Options()
options.add_argument("--headless")
options.add_argument("--disable-gpu")
options.add_argument("--window-size=1920x1080")
options.add_argument("user-agent=Mozilla/5.0")

# Create driver
driver = webdriver.Chrome(options=options)

# Open the UIDAI Aadhaar site
url = "https://myaadhaar.uidai.gov.in/"
driver.get(url)

# Wait for the page to fully load
time.sleep(7)  # Adjust if content loads slowly due to JavaScript

# Get the rendered HTML after JS loads
html = driver.page_source
soup = BeautifulSoup(html, "html.parser")

# Extract all <a> tag links
links = []
for tag in soup.find_all("a", href=True):
    href = tag['href']
    if href.startswith("http") or href.startswith("/"):
        links.append(href)

# Convert relative links to absolute
absolute_links = []
for link in links:
    if link.startswith("http"):
        absolute_links.append(link)
    else:
        absolute_links.append("https://myaadhaar.uidai.gov.in" + link)

# Remove duplicate links
absolute_links = list(set(absolute_links))

# Save to CSV
with open("myaadhaar_links_selenium.csv", "w", newline="", encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(["URL"])
    for link in absolute_links:
        writer.writerow([link])

print(f" Saved {len(absolute_links)} URLs to myaadhaar_links_selenium.csv")

# Close the driver
driver.quit()

