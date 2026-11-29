import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import json

#Загрузка данных из JSON 

with open("events.json", "r", encoding="utf-8") as file:
    data = json.load(file, strict = False)

# Преорбразование списка событий
df = pd.DataFrame(data["events"])


print(f"Первые 5 событий:\\n{df.head()}")
print(df.info)

# Подчет кол-ва событий каждого типа
event_count = df["signature"].value_counts()

print("\\nКоличество событий по типам")
print(event_count)

#Построение графика распеделения


plt.figure(figsize=(12,8))
sns.barplot(x=event_count.values, y=event_count.index, orient="h")
plt.title("Распределение событий информационной безопасности")
plt.xlabel("Количество событий")
plt.ylabel("Тип события (signature)")
plt.tight_layout()
plt.savefig("events_distribution.png", dpi=300)
plt.show()