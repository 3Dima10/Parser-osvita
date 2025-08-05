import requests
from bs4 import BeautifulSoup

# Укажи ссылку сюда
URL = str(input("url: "))

# Подставим User-Agent чтобы не заблокировали
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

response = requests.get(URL, headers=headers)

# Проверим, загрузилась ли страница
if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")
    table = soup.find("table")

    priority_1_entries = []

    for row in table.find_all("tr")[1:]:
        columns = row.find_all("td")
        if not columns:
            continue

        priority = columns[-1].text.strip()
        if priority == "1":
            number = columns[0].text.strip()
            priority_1_entries.append(number)

    print("Количество заяв с приоритетом 1:", len(priority_1_entries))
    print("Номера заявок:")
    for number in priority_1_entries:
        print(number)
else:
    print("Ошибка загрузки страницы:", response.status_code)
