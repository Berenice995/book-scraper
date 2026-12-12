import requests
from bs4 import BeautifulSoup
import csv

def scrape_books():
    url = "https://books.toscrape.com/"
    response = requests.get(url)
    response.encoding = 'utf-8'

    if response.status_code != 200:
        print(f"Error: Failed to fetch page. Status code: {response.status_code}")
        return

    soup = BeautifulSoup(response.text, 'html.parser')
    books = soup.find_all('article', class_='product_pod')

    # 1. Open a new CSV file in write mode
    with open('book_data.csv', 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)

        # 2. Write the Header Row (the column names)
        writer.writerow(['Title', 'Price', 'Rating'])

        # 3. Loop through the books and write the data
        for book in books:
            title = book.find('h3').find('a')['title']
            price = book.find('p', class_='price_color').text
            rating_tag = book.find('p', class_='star-rating')
            rating = rating_tag['class'][1]

            # Write a row of data for each book
            writer.writerow([title, price, rating])
    print("Scraping complete! Data saved to book_data.csv")

# This is the entry point of the script
if __name__=="__main__":
    scrape_books()