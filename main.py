import sys
import sqlite3
from PyQt6.QtWidgets import QApplication, QMainWindow, QTableWidgetItem
from PyQt6 import uic


class CoffeeApp(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi('main.ui', self)
        self.load_data()
        self.setWindowTitle("Кофейная карта")
        self.show()

    def load_data(self):
        try:
            conn = sqlite3.connect('create_db.py')
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM coffee")
            data = cursor.fetchall()

            self.tableWidget.setRowCount(len(data))
            self.tableWidget.setColumnCount(7)
            headers = ['ID', 'Название сорта', 'Степень обжарки',
                       'Молотый/в зернах', 'Описание вкуса', 'Цена (руб)', 'Объем упаковки (г)']
            self.tableWidget.setHorizontalHeaderLabels(headers)

            for row_num, row_data in enumerate(data):
                for col_num, col_data in enumerate(row_data):
                    item = QTableWidgetItem(str(col_data))
                    self.tableWidget.setItem(row_num, col_num, item)

            self.tableWidget.resizeColumnsToContents()
            conn.close()
        except sqlite3.Error as e:
            print(f"Ошибка базы данных: {e}")
        except Exception as e:
            print(f"Ошибка: {e}")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = CoffeeApp()
    sys.exit(app.exec())