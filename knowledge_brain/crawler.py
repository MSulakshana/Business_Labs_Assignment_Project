import requests #communicates with website to download the sitemap
import xml.etree.ElementTree as ET # reads xml files
from urllib.robotparser import RobotFileParser # checks if the website allows crawling
from bs4 import BeautifulSoup
import re
from pathlib import Path
from knowledge_brain.config import article_dir, user_agent, request_timeout, source_directory_url

#import our project configuration
from knowledge_brain.config import(
    source_directory_url,
    request_timeout,
    user_agent
)

def inspect_sitemap():
    # checks if the website allows crawling
    robos_url = "https://support.brilliantdirectories.com/robots.txt"

    robots_response =requests.get(robos_url,
                                 headers = {"User-Agent": user_agent},
                                 timeout = request_timeout
                                 )
    if robots_response.status_code == 404:
        print("No robots.txt file found. Proceeding with crawling.")
        return 
    robots_response.raise_for_status()

    robots = RobotFileParser() #creates a parser for robots.txt
    robots.set_url(robos_url) # associates it with the robots file address
    robots.parse(robots_response.text.splitlines()) #parse the robots.txt file/reads the rules from the downloaded text

    if not robots.can_fetch(user_agent, source_directory_url):
        print("Crawling is not allowed by robots.txt. Exiting")
        return
    #download the source directory (sitemap.xml)
    response = requests.get(source_directory_url,
                            headers = {"User-Agent": user_agent},
                            timeout = request_timeout
                            )
    response.raise_for_status() # raises an error if the request was unsuccessful
     # reads the XML file
    root = ET.fromstring(response.content) #converts the xml file into a python / tree structure that can be transversed and manipulated
    urls = []

    for element in root.iter(): #root is main XML element, iter() method visits all the elments in the XML tree, including nested elements. It returns an iterator that yields each element in the tree one by one. 
        if element.tag.split("}")[-1] == "loc": # element tag gets the elements name
            if element.text: #gets the url stored inside the loc 
                urls.append(element.text.strip())
    print("Total URLs found in source directory:", len(urls))
    print("\n First 7 URLs:")
    for url in urls[:7]:
        print(url)

    return urls


# TASK 2: Download one help article
def download_one_article(url):

    response = requests.get(
        url,
        headers={"User-Agent": user_agent},
        timeout=request_timeout
    )

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.title.get_text(strip=True) if soup.title else "No title found"

    content = soup.get_text(separator=" ", strip=True)

    print("\nARTICLE TITLE:")
    print(title)

    print("\nARTICLE CONTENT:")
    print(content[:2000])

    article_dir.mkdir(parents = True, exist_ok = True) # Create the articles folder if it doesn't exist
    # Create a safe filename from the article title
    filename = re.sub(r'[\\/*?:"<>|]', "", title)

    file_path = article_dir/ f"{filename}.txt"
    with open(file_path, "w", encoding = "utf-8") as file:
        file.write(f"title:{title}\n")
        file.write(f"URL:{url}\n\n")
        file.write(content)
    print("Article saved at:", file_path)



if __name__ == "__main__":

    urls = inspect_sitemap()

    article_urls = [
        url for url in urls
        if "/support/solutions/" in url
    ]

    for url in article_urls[:5]:
        download_one_article(url)