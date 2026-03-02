import requests as req
from bs4 import BeautifulSoup as bs
import sys

def get_Website(url):
    header = {
        "User-Agent" : "Mozilla"
    }
    web = req.get(url,headers=header)
    return web.text

url = sys.argv[1] if len(sys.argv) > 1 else ""
url = url if url.startswith("https://") else "https://" + url
if not url:
    raise Exception("URL not found")

html = get_Website(url)



def get_Title_Body_Links(html):
    
    soups = bs(html,"html.parser")
    title = ""
    
    if soups.title:
        title = soups.title.string

    if soups.body:
        body = soups.body.get_text(separator="\n")
    else:
        body = ""

    cleanedBody = ""
    for char in body:
        if char.isalnum():
            cleanedBody += char
        else:
            cleanedBody += " "
    webLink = []
    for webAnchor in soups.find_all("a"):
        href_Value = webAnchor.get("href")
        if href_Value:
            webLink.append(href_Value)
    
    return title , cleanedBody , webLink

if __name__ == "__main__":
    title , body , links = get_Title_Body_Links(html)
    print(title)
    print(body)
    for link in links:
        print(link)