from bs4 import BeautifulSoup
import requests
import smtplib

YOUR_EMAIL = "YOUR EMAIL"

url = "URL OF THE PRODUCT YOU WANT TO TRACK"


response = requests.get(url)

soup = BeautifulSoup(response.content, "html.parser")

price = soup.find(class_="a-offscreen").get_text()

price_without_currency = price.split("$")[1]

price_as_float = float(price_without_currency)
print(price_as_float)
title = soup.find(id="productTitle").get_text().strip()
print(title)

BUY_PRICE = "SET YOUR DESIRED PRICE"
YOUR_SMTP_ADDRESS = "smtp-mail.outlook.com"
YOUR_PASSWORD = "Rishabh@123"
if price_as_float < BUY_PRICE:
    message = f"{title} is on sale for {price}!"

    with smtplib.SMTP(YOUR_SMTP_ADDRESS, port=587) as connection:
        connection.starttls()
        result = connection.login(YOUR_EMAIL, YOUR_PASSWORD)
        connection.sendmail(
            from_addr=YOUR_EMAIL,
            to_addrs=YOUR_EMAIL,
            msg=f"Subject:Amazon Price Alert!\n\n{message}\n{url}".encode("utf-8")
        )
