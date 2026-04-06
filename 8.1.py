country = {"Канада": "Оттава", "Барбадос": "Бриджтаун", "США": "Вашингтон", "Гондурас": "Тегусигальпа", "Мексика": "Мехико"}
for key, value in country.items():
    print(key, "-", value)#a
ask = input("Выберите страну: ")
print(f"Столица: {country.get(ask, 'Такой страны нет в базе')}")#b
list_keys = list(country.keys())
list_keys.sort()
print("Страны по алфавиту: ")#c
for i in list_keys:
    print(i, "-", country[i])