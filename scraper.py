import requests 
from bs4 import BeautifulSoup  
import pandas as pd 

url = "https://quotes.toscrape.com"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")
quotes = soup.find_all("div", class_="quote")

data = []
for q in quotes:
    text = q.find("span", class_="text").text  
    author = q.find("small", class_="author").text 
    data.append({"Quote": text, "Author": author}) 

df = pd.DataFrame(data)

df.to_excel("quotes.xlsx", index=False)

print("Data saved to quotes.xlsx successfully.")
