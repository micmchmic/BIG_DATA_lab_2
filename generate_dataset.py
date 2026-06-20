import random
import csv

# ----- Параметры -----
NUM_ROWS = 120000
OUTPUT_FILE = r"D:\Laba_2\data\dataset_100k.csv"

# ----- Имена (60 штук) -----
first_names = [
    "James","John","Robert","Michael","William","David","Richard","Joseph","Thomas","Charles",
    "Christopher","Daniel","Matthew","Anthony","Donald","Mark","Paul","Steven","Andrew","Kenneth",
    "Joshua","Kevin","Brian","George","Edward","Ronald","Timothy","Jason","Jeffrey","Ryan",
    "Mary","Patricia","Jennifer","Linda","Elizabeth","Barbara","Susan","Jessica","Sarah","Karen",
    "Nancy","Lisa","Betty","Margaret","Sandra","Ashley","Kimberly","Emily","Donna","Michelle",
    "Carol","Amanda","Melissa","Deborah","Stephanie","Rebecca","Laura","Helen","Sharon","Anna"
]

# ----- Фамилии (40 штук) -----
last_names = [
    "Smith","Johnson","Williams","Brown","Jones","Garcia","Miller","Davis","Rodriguez","Martinez",
    "Hernandez","Lopez","Gonzalez","Wilson","Anderson","Thomas","Taylor","Moore","Jackson","Martin",
    "Lee","White","Harris","Clark","Lewis","Robinson","Walker","Young","Allen","King",
    "Wright","Scott","Torres","Nguyen","Hill","Flores","Green","Adams","Baker","Nelson"
]

# ----- Приставки (6 штук) -----
prefixes = ["van", "von", "del", "di", "la", "de"]

# ----- Города Оклахомы (10 штук) -----
cities = [
    "Oklahoma City", "Tulsa", "Norman", "Broken Arrow", "Edmond",
    "Lawton", "Moore", "Midwest City", "Enid", "Stillwater"
]

# ----- Вероятность добавить приставку к фамилии -----
PREFIX_PROB = 0.3  # 30%

# ----- Генерация данных -----
data = []
for _ in range(NUM_ROWS):
    name = random.choice(first_names)
    surname = random.choice(last_names)
    if random.random() < PREFIX_PROB:
        prefix = random.choice(prefixes)
        surname = f"{prefix} {surname}"
    city = random.choice(cities)
    age = random.randint(18, 81)
    gender = random.randint(0, 1)
    married = random.randint(0, 1)
    num_of_kids = random.randint(0, 6)
    data.append([name, surname, city, age, gender, married, num_of_kids])

# ----- Сохранение в CSV -----
with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "surname", "city", "age", "gender", "married", "num_of_kids"])
    writer.writerows(data)

print(f"Датасет сгенерирован: {OUTPUT_FILE}")
print(f"Количество строк: {NUM_ROWS}")