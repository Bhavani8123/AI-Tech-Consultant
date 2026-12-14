
import requests
import xml.etree.ElementTree as ET

# Sitemap URL from the assignment
SITEMAP_URL = "https://support.brilliantdirectories.com/support/sitemap.xml"


def get_sitemap_urls():
    print("Connecting to sitemap...")

    # Send a request to the website
    response = requests.get(
        SITEMAP_URL,
        timeout=30,
        headers={"User-Agent": "AI-Tech-Consultant/1.0"}
    )

    # Check whether the request was successful
    response.raise_for_status()

    print("Sitemap downloaded successfully!")

    # Read XML data
    root = ET.fromstring(response.content)

    urls = []

    # Find all URL locations
    for element in root.iter():
        if element.tag.endswith("loc") and element.text:
            urls.append(element.text.strip())

    return urls


# Run the crawler
if __name__ == "__main__":
    try:
        sitemap_urls = get_sitemap_urls()

        print("\nTotal URLs found:", len(sitemap_urls))

        for url in sitemap_urls[:10]:
            print(url)

    except requests.RequestException as error:
        print("Website request failed:", error)

    except ET.ParseError as error:
        print("Could not read sitemap XML:", error)
