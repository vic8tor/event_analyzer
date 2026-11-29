import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import json

#Загрузка данных из JSON 

with open("events.json", "r", encoding="utf-8") as file:
    data = json.load(file, strict = False)

# Преорбразование списка событий
df = pd.DataFrame(data["events"])


print(f"Первые 5 событий: {df.head()}")
print(df.info)

# Подчет кол-ва событий каждого типа
event_count = df["signature"].value_counts()

print(event_count)