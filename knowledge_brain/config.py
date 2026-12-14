from pathlib import Path

# Project root directory
root_dir = Path(__file__).resolve().parent.parent

#source_directory
source_directory_url = ("https://support.brilliantdirectories.com/support/sitemap.xml")

#Data storage directory
data_dir = root_dir / "data"
article_dir = data_dir / "articles"

#crawler configuration
request_timeout = 30 #seconds
request_delay = 2

#browser configuration
user_agent = "Business_Labs_Assignment_project/1.0"