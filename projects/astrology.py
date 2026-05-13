import os
from urllib.request import urlopen

# python3 -m pip install beautifulsoup4
from bs4 import BeautifulSoup

url = "https://psychologicallyastrology.com/2026/03/14/the-new-vedic-year-of-defeat-2026-27/"
html = urlopen(url).read()

# job_elements = results.find_all("div", class_="card-content")

soup = BeautifulSoup(html, features="html.parser")

# kill all script and style elements
for script in soup(["script", "style"]):
    script.extract()  # rip it out

# get title
title_element = soup.find("h1", class_="wp-block-post-title")
title_text = title_element.get_text()
# print(title_element.get_text())

# get text
job_elements = soup.css.select(".entry-content")

for job_element in job_elements:
    if job_element.get_text != "":
        text = job_element.get_text()

# print(job_element.get_text(), end="\n" * 2)
# text = soup.find(class_="entry-content").get_text()
# text = soup.get_text()

# break into lines and remove leading and trailing space on each
lines = (line.strip() for line in text.splitlines())
# break multi-headlines into a line each
chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
# drop blank lines
text = "\n".join(chunk for chunk in chunks if chunk)

text = f"# {title_text}\n{text}\n#astrology"

f = open("extracted.md", "w")
f.write(text)
f.close()
