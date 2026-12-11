import csv
from datetime import datetime
import json
import urllib.request

url = "https://cbr-xml-daily.ru"
response = urllib.request.urlopen(url)
data = json.loads(response.read().decode("utf-8"))

usd = data["Valute"]["USD"]["Value"]
eur = data["Valute"]["EUR"]["Value"]
cny = data["Valute"]["CNY"]["Value"]
now = datetime.now().strftime("%Y-%m-%d %H:%M")

with open("rates.csv", mode="a", newline="", encoding="utf-8-sig") as file:
  writer = csv.writer(file, delimiter=";")
  writer.writerow([now, f"USD: {usd}", f"EUR: {eur}", f"CNY: {cny}"])

print("Готово! Данные записаны в таблицу rates.csv:")
print(f"Дата: {now} | Доллар: {usd} ₽ | Евро: {eur} ₽ | Юань: {cny} ₽")
