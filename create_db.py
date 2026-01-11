import sqlite3


def init_database():
    conn = sqlite3.connect('coffee.sqlite')
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS coffee (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        roast_level TEXT NOT NULL,
        ground_or_beans TEXT NOT NULL,
        taste_description TEXT,
        price REAL NOT NULL,
        package_volume INTEGER NOT NULL
    )
    ''')

    cursor.execute("DELETE FROM coffee")

    coffee_samples = [
        ('Эфиопия Иргачеф', 'Светлая', 'В зернах', 'Яркий, с нотами бергамота и жасмина', 1450.0, 250),
        ('Колумбия Супремо', 'Средняя', 'Молотый', 'Сбалансированный, с ореховыми и шоколадными нотами', 980.0, 200),
        ('Бразилия Сантос', 'Средняя', 'В зернах', 'Сладкий, с нотами молочного шоколада и орехов', 850.0, 500),
        ('Гватемала Антигуа', 'Темная', 'Молотый', 'Пряный, с дымными нотами и карамельным послевкусием', 1200.0, 250),
        ('Кения АА', 'Светлая', 'В зернах', 'Ягодный, с винными нотами и яркой кислотностью', 1650.0, 200),
        ('Суматра Манделинг', 'Темная', 'Молотый', 'Землистый, плотный, с травянистыми нотами', 1100.0, 300),
        ('Коста-Рика Тарразу', 'Средняя', 'В зернах', 'Чистый, с нотами персика и карамели', 1350.0, 250),
        ('Йемен Мокка', 'Темная', 'Молотый', 'Пряный, шоколадный, с винными нотами', 1800.0, 200)
    ]

    cursor.executemany('''INSERT INTO coffee 
                          (name, roast_level, ground_or_beans, taste_description, price, package_volume) 
                          VALUES (?, ?, ?, ?, ?, ?)''', coffee_samples)

    conn.commit()
    conn.close()
    print("✅ База данных 'coffee.sqlite' успешно создана и заполнена!")
    print(f"✅ Добавлено {len(coffee_samples)} записей о кофе.")


if __name__ == '__main__':
    init_database()