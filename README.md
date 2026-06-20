### Датасет:
Сгенерирован скриптом «generate_dataset.py» - 120 000 строк.
Признаки:
•	name - строка
•	surname – строка
•	city - строка
•	age – целое, 18-81
•	gender – бинарный 0/1
•	married – бинарный 0/1
•	num_of_kids – целое, 0-6


### Развёртывание Hadoop:
Windows + WSL2 (Ubuntu) – Docker не захотел работать. Я так и не понял, в чём дело.
Конфигурации: 1 NameNode, 1 DataNode – псевдораспределённый режим
В WSL2 ограничения памяти не вводились. В рабочем кластере нужно было бы установить лимиты для NameNode DataNode.
Файл dataset_100k.csv (несмотря на то, что там 120к строк, а не 100) загружен в HDFS в /input.
<img width="974" height="488" alt="image" src="https://github.com/user-attachments/assets/02ef2fcb-e72e-4553-8471-5865b0b90dc5" />
<img width="974" height="619" alt="image" src="https://github.com/user-attachments/assets/a7354a97-0f3c-46b9-a319-d7a965eb26fb" />
<img width="974" height="601" alt="image" src="https://github.com/user-attachments/assets/d78774e9-207f-4a58-abe0-077e8bc5ba5e" />


### Spark:
-	Без оптимизаций: чтение CSV, фильтр age>30, группировка по city и gender, аггрегация по среднему возрасту/количеству, сортировка, запись результата в HDFS.
-	Оптимизированное: использование .cache(), .repartition – 4/8, spark.default.parallelism, spark.sql.shuffle.partitions
-	Все логи содержат загрузку, фильтрацию, группировку, запись, уровень логирования установлен в WARN
-	Замеры времени и памяти осуществлены с помощью time.time() и psutil.Process().memory_info().rss.


### 4 Эксперимента:
| №   | Конфигурация                    | Параллелизм (`spark.default.parallelism`)  | Оптимизации                     |
|-----|---------------------------------|--------------------------------------------|---------------------------------|
| 1   | 1 DataNode, базовое             | 2                                          | Нет                             |
| 2   | 1 DataNode, оптимизированное    | 4                                          | `.cache()`, `.repartition(4)`   |
| 3   | 3 DataNode (имитация), базовое  | 6                                          | Нет                             |
| 4   | 3 DataNode (имитация), оптим.   | 8                                          | `.cache()`, `.repartition(8)`   |


### Результаты

| Эксперимент                 | Время (сек) | Память (МБ) |
|-----------------------------|-------------|-------------|
| 1 Node Basic                | 14.57       | 33.64       |
| 1 Node Optimized            | 12.93       | 33.39       |
| 3 Nodes Basic               | 11.49       | 33.51       |
| 3 Nodes Optimized           | 12.68       | 33.60       |

<img width="974" height="609" alt="image" src="https://github.com/user-attachments/assets/9e1d99ca-ef74-4340-9576-7af7f2976f34" />
<img width="974" height="609" alt="image" src="https://github.com/user-attachments/assets/c84ca9c8-f534-4b67-b65a-cefef5de6d9c" />

Время 3 Nodes Optimized больше, чем время 3 Nodes Basic – скорее всего, всё из-за малого объёма данных – расход времени на shuffle и управление задачами превысили выигрыш от параллельной обработки.
Потребление памяти, измеренное через RSS Python-процесса, оставалось примерно одинаковым  во всех экспериментах, поскольку данные невелики и основная память используется внутри JVM Spark. 

