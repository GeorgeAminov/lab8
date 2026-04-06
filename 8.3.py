students = {"Нолан": {"Португальский", "Английский"}, "Собчак": {"Русский", "Китайский"}, "Рейган": {"Английский", "Испанский"}, "Ланьков": {"Корейский", "Китайский"}}
all_language = set()
china = list()
for key, value in students.items():
    if "Китайский" in value:
        china.append(key)
    all_language.update(value)
print(f"Студенты знают {len(all_language)} разных языков.\nЯзыки которые знают студенты: {sorted(all_language)}\nСтуденты знающие китайский: {china}")