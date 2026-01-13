import requests
from bs4 import BeautifulSoup

def list_csv_files(base_url: str):
    res = requests.get(base_url, timeout=30)
    res.raise_for_status()

    soup = BeautifulSoup(res.text, "html.parser")
    return [
        a["href"]
        for a in soup.find_all("a")
        if a["href"].endswith(".csv")
    ]
