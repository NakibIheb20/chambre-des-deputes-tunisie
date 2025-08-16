from connect_db import db_conn
import sys
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from PyQt5.QtWidgets import QMainWindow, QApplication, QTableWidgetItem, QMessageBox
from os import path
from PyQt5.uic import loadUiType

Ui_MainWindow = loadUiType(
    path.join(path.dirname(__file__), "interface_audience.ui"))[0]


class Main(QMainWindow):
    def __init__(self, parent=None):
        super(Main, self).__init__(parent)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.GET_DATA()

        self.ui.add_btn.clicked.connect(self.ADD_DATA)
        self.ui.refresh_btn.clicked.connect(self.GET_DATA)

			
    def GET_DATA(self):
		try:
			connection = db_conn()
			query = '''SELECT * FROM audience'''
	        with connection.cursor() as cursor:
				cursor.execute(query)
                data = cursor.fetchall()
            self.ui.table.setRowCount(0)
            for row_number, row_data in enumerate(data):
                self.ui.table.insertRow(row_number)
                for column_number, data_item in enumerate(row_data):
                    item = QTableWidgetItem(str(data_item))
                    self.ui.table.setItem(row_number, column_number, item)
    except Exception as e:
        QMessageBox.warning(
            self, "Erreur", f"Erreur lors de la récupération des données : {e}")
    finally:
        connection.close()


    def ADD_DATA(self):
		libelle = self.ui.libelle.text()
		structure = self.ui.structure.text()
		categorie = self.ui.categorie.text()

    # Check if all input fields are filled
        if not sujet or not etape or not type_projet or not categorie or not FK_commission:
			QMessageBox.warning(
            self, "Erreur", "Veuillez remplir tous les champs.")
        return

        connection = db_conn()
        query = "INSERT INTO audience (libelle,structure,categorie) VALUES (%s, %s, %s)"
        try:
			with connection.cursor() as cursor:
				cursor.execute(
                query, (libelle, structure, categorie))
                connection.commit()
                print("Ajout réussi !")
				row_count = self.ui.table.rowCount()
				self.ui.table.insertRow(row_count)
				self.ui.table.setItem(
					row_count, 0, QTableWidgetItem(str(cursor.lastrowid)))
				self.ui.table.setItem(row_count, 1, QTableWidgetItem(libelle))
				self.ui.table.setItem(
						row_count, 2, QTableWidgetItem(structure))
				self.ui.table.setItem(
                row_count, 3, QTableWidgetItem(categorie))

        except Exception as e:
			print(f"Erreur lors de l'ajout des données : {e}")
        QMessageBox.critical(
            self, "Erreur", "Erreur lors de l'ajout des données.")

    finally:
        connection.close()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Main()
    window.show()
    sys.exit(app.exec_())
