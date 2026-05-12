
# IMPORTING LIBRARIES

import requests
from bs4 import BeautifulSoup
import pandas as pd
import json



# USER INPUT


url = input("Enter Website URL: ")


# HEADERS


headers = {
   "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    
    "Accept-Language": "en-US,en;q=0.9",
    
    "Accept": (
        "text/html,application/xhtml+xml,"
        "application/xml;q=0.9,image/webp,*/*;q=0.8"
    ),
    
    "Connection": "keep-alive"
}


# SEND HTTP REQUEST


try:
    response = requests.get(url, headers=headers)

    # CHECK STATUS CODE
    if response.status_code == 200:
        print("\nWebsite Connected Successfully\n")

    else:
        print(f"Failed to connect. Status Code: {response.status_code}")
        exit()

except Exception as e:
    print("Error:", e)
    exit()


# PARSE HTML


soup = BeautifulSoup(response.text, "lxml")



# EXTRACT WEBSITE TITLE

title = soup.title.string if soup.title else "No Title Found"

print("=" * 50)
print("WEBSITE TITLE")
print("=" * 50)
print(title)



# EXTRACT HEADINGS


print("\n" + "=" * 50)
print("HEADINGS")
print("=" * 50)

headings = []

for heading in soup.find_all(["h1", "h2", "h3"]):
    text = heading.get_text(strip=True)

    if text:
        headings.append(text)
        print(text)



# EXTRACT PARAGRAPHS


print("\n" + "=" * 50)
print("PARAGRAPHS")
print("=" * 50)

paragraphs = []

for para in soup.find_all("p"):
    text = para.get_text(strip=True)

    if text:
        paragraphs.append(text)
        print(text)



# EXTRACT LINKS


print("\n" + "=" * 50)
print("LINKS")
print("=" * 50)

links = []

for link in soup.find_all("a"):

    href = link.get("href")

    if href:
        links.append(href)
        print(href)



# EXTRACT IMAGES


print("\n" + "=" * 50)
print("IMAGES")
print("=" * 50)

images = []

for img in soup.find_all("img"):

    src = img.get("src")

    if src:
        images.append(src)
        print(src)



# STORE DATA IN DICTIONARY
# ==========================================

data = {
    "Title": title,
    "Headings": headings,
    "Paragraphs": paragraphs,
    "Links": links,
    "Images": images
}


# ==========================================
# SAVE DATA TO JSON FILE
# ==========================================

with open("output.json", "w", encoding="utf-8") as json_file:

    json.dump(data, json_file, indent=4)

print("\nJSON File Saved Successfully")


# ==========================================
# SAVE DATA TO CSV FILE
# ==========================================

csv_data = []

# STORE HEADINGS
for item in headings:
    csv_data.append({
        "Type": "Heading",
        "Content": item
    })

# STORE PARAGRAPHS
for item in paragraphs:
    csv_data.append({
        "Type": "Paragraph",
        "Content": item
    })

# STORE LINKS
for item in links:
    csv_data.append({
        "Type": "Link",
        "Content": item
    })

# STORE IMAGES
for item in images:
    csv_data.append({
        "Type": "Image",
        "Content": item
    })


# CREATE DATAFRAME
df = pd.DataFrame(csv_data)

# SAVE CSV
df.to_csv("output.csv", index=False)

print("CSV File Saved Successfully")


# ==========================================
# PROJECT COMPLETED
# ==========================================

print("\n" + "=" * 50)
print("WEB SCRAPING COMPLETED")
print("=" * 50)