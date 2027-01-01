import requests
from bs4 import BeautifulSoup

urls = [
    "https://www.servicenow.com/docs/r/telecom-network-inventory/telecommunications-network-inventory/telecom-network-inventory.html",
    "https://www.servicenow.com/docs/r/telecom-network-inventory/telecommunications-network-inventory/exploring-telecommunicatons-network-inventory.html",
    "https://www.servicenow.com/docs/r/telecom-network-inventory/telecommunications-network-inventory/uses-for-network-inventory-data.html",
    "https://www.servicenow.com/docs/r/telecom-service-ops/telecommunications-service-operations-management/tsom-visibility.html"
]

headers = {"User-Agent": "Mozilla/5.0"}

for url in urls:
    try:
        response = requests.get(url, headers=headers, timeout=20)

        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
            tag.decompose()

        text = soup.get_text(" ", strip=True)

        print("\nURL:", url)
        print("Status:", response.status_code)
        print("Extracted characters:", len(text))
        print("Preview:", text[:350])
        print("-" * 70)

    except Exception as error:
        print("\nERROR:", url, error)