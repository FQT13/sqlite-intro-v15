
import sqlite3
from pathlib import Path

# Определяем папку, в которой находится программа
folder = Path(__file__).resolve().parent

# Подключаемся к базе данных
con = sqlite3.connect(folder / "app.db")


# Шаг 1. Создание таблицы rooms
con.execute("""
CREATE TABLE IF NOT EXISTS rooms (
    id INTEGER PRIMARY KEY,
    name TEXT,
    category TEXT,
    value INTEGER
)
""")


# Шаг 2. Подготовка исходных записей
data = [
    ("Аудитория 101", "Корпус А", 25),
    ("Аудитория 102", "Корпус А", 40),
    ("Аудитория 103", "Корпус А", 35),
    ("Аудитория 201", "Корпус Б", 20),
    ("Аудитория 202", "Корпус Б", 50),
    ("Аудитория 203", "Корпус Б", 30),
    ("Аудитория 301", "Корпус В", 45),
    ("Аудитория 302", "Корпус В", 15)
]

# Проверяем количество записей в таблице
count = con.execute(
    "SELECT COUNT(*) FROM rooms"
).fetchone()[0]

# Добавляем данные, если таблица пустая
if count == 0:
    con.executemany(
        "INSERT INTO rooms (name, category, value) "
        "VALUES (?, ?, ?)",
        data
    )
    con.commit()
print("\nВСЕ ЗАПИСИ:")

rows = con.execute(
    "SELECT * FROM rooms ORDER BY id"
).fetchall()

for row in rows:
    print(row)
print("\nАУДИТОРИИ КОРПУСА А:")

chosen_category = "Корпус А"

rows = con.execute(
    "SELECT * FROM rooms WHERE category = ?",
    (chosen_category,)
).fetchall()

for row in rows:
    print(row)
print("\nАУДИТОРИИ, ГДЕ БОЛЬШЕ 30 МЕСТ:")

limit = 30

rows = con.execute(
    "SELECT * FROM rooms WHERE value > ?",
    (limit,)
).fetchall()

for row in rows:
    print(row)
print("\nСОРТИРОВКА ПО КОЛИЧЕСТВУ МЕСТ:")

rows = con.execute(
    "SELECT * FROM rooms ORDER BY value DESC, id ASC"
).fetchall()

for row in rows:
    print(row)
print("\nИЗМЕНЕНИЕ ЗАПИСИ:")

record_id = 1
new_value = 28

con.execute(
    "UPDATE rooms SET value = ? WHERE id = ?",
    (new_value, record_id)
)

con.commit()

print(con.execute(
    "SELECT * FROM rooms WHERE id = ?",
    (record_id,)
).fetchone())
print("\nУДАЛЕНИЕ ЗАПИСИ:")

record_id = 8

con.execute(
    "DELETE FROM rooms WHERE id = ?",
    (record_id,)
)

con.commit()
print("\nИТОГОВАЯ ТАБЛИЦА:")

rows = con.execute(
    "SELECT * FROM rooms ORDER BY id"
).fetchall()

for row in rows:
    print(row)

con.close()

print("\nСоединение с базой данных закрыто.")


# Шаг 3. Вывод всех записей
print("\nВСЕ ЗАПИСИ:")

rows = con.execute(
    "SELECT * FROM rooms ORDER BY id"
).fetchall()

for row in rows:
    print(row)


# Шаг 4. Выбор аудиторий корпуса А
print("\nАУДИТОРИИ КОРПУСА А:")

chosen_category = "Корпус А"

rows = con.execute(
    "SELECT * FROM rooms WHERE category = ?",
    (chosen_category,)
).fetchall()

for row in rows:
    print(row)


# Шаг 5. Выбор аудиторий, где больше 30 мест
print("\nАУДИТОРИИ, ГДЕ БОЛЬШЕ 30 МЕСТ:")

limit = 30

rows = con.execute(
    "SELECT * FROM rooms WHERE value > ?",
    (limit,)
).fetchall()

for row in rows:
    print(row)


# Шаг 6. Сортировка по количеству мест по убыванию
print("\nСОРТИРОВКА ПО КОЛИЧЕСТВУ МЕСТ:")

rows = con.execute(
    "SELECT * FROM rooms ORDER BY value DESC, id ASC"
).fetchall()

for row in rows:
    print(row)


# Шаг 7. Изменение количества мест
print("\nИЗМЕНЕНИЕ ЗАПИСИ:")

record_id = 1
new_value = 28

con.execute(
    "UPDATE rooms SET value = ? WHERE id = ?",
    (new_value, record_id)
)

con.commit()

print("Изменённая запись:")

print(con.execute(
    "SELECT * FROM rooms WHERE id = ?",
    (record_id,)
).fetchone())


# Шаг 8. Удаление другой записи
print("\nУДАЛЕНИЕ ЗАПИСИ:")

record_id = 8

con.execute(
    "DELETE FROM rooms WHERE id = ?",
    (record_id,)
)

con.commit()


# Вывод итоговой таблицы
print("\nИТОГОВАЯ ТАБЛИЦА:")

rows = con.execute(
    "SELECT * FROM rooms ORDER BY id"
).fetchall()

for row in rows:
    print(row)


# Закрытие соединения с базой данных
con.close()

print("\nСоединение с базой данных закрыто.")
