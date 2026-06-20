import os
import re
import pandas as pd
import matplotlib.pyplot as plt

# Путь к папке с логами (относительно текущей)
log_dir = r"D:\Laba_2\logs"

# Ожидаемые имена файлов в порядке экспериментов
log_files = [
    "exp1_1node_basic.log",
    "exp2_1node_opt.log",
    "exp3_3node_basic.log",
    "exp4_3node_opt.log"
]

experiment_names = [
    "1 Node Basic",
    "1 Node Optimized",
    "3 Nodes Basic",
    "3 Nodes Optimized"
]

data = []

for log_file, name in zip(log_files, experiment_names):
    file_path = os.path.join(log_dir, log_file)
    if not os.path.exists(file_path):
        print(f"Предупреждение: файл {file_path} не найден, пропускаем.")
        continue
    with open(file_path, 'r') as f:
        content = f.read()
    # Извлекаем время и память
    time_match = re.search(r"elapsed_seconds=([\d.]+)", content)
    mem_match = re.search(r"peak_memory_mb=([\d.]+)", content)
    if time_match and mem_match:
        elapsed = float(time_match.group(1))
        memory = float(mem_match.group(1))
        data.append([name, elapsed, memory])
    else:
        print(f"Ошибка: не удалось извлечь данные из {log_file}")

if not data:
    print("Не найдено ни одного корректного лог-файла. Проверьте содержимое папки logs.")
    exit()

# Создаём DataFrame
df = pd.DataFrame(data, columns=["Experiment", "Time (s)", "Memory (MB)"])

# Сохраняем CSV
df.to_csv("summary.csv", index=False)
print("Сохранён summary.csv")

# График времени
plt.figure(figsize=(8, 5))
plt.bar(df["Experiment"], df["Time (s)"], color="skyblue")
plt.title("Сравнение времени выполнения", fontsize=14)
plt.ylabel("Время (секунды)", fontsize=12)
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("time_chart.png", dpi=150)
plt.show()

# График памяти
plt.figure(figsize=(8, 5))
plt.bar(df["Experiment"], df["Memory (MB)"], color="lightcoral")
plt.title("Сравнение использования памяти", fontsize=14)
plt.ylabel("Память (MB)", fontsize=12)
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("memory_chart.png", dpi=150)
plt.show()

print("Графики сохранены: time_chart.png и memory_chart.png")