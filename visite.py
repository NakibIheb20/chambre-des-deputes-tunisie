from connect_db import db_conn
import sys
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from PyQt5.QtWidgets import QMainWindow, QApplication, QTableWidgetItem, QMessageBox
from os import path
from PyQt5.uic import loadUiType
from datetime import datetime
from PyQt5.QtWidgets import QSpinBox

Ui_MainWindow = loadUiType(
    path.join(path.dirname(__file__), "interface_visite.ui"))[0]


class Main(QMainWindow):
    def __init__(self, parent=None):
        super(Main, self).__init__(parent)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.Handle_Buttons()
        self.GET_DATA()

    def Handle_Buttons(self):
        self.ui.refresh_btn.clicked.connect(self.GET_DATA)
        self.ui.add_btn.clicked.connect(self.ADD_DATA)

    def GET_DATA(self):
        try:
            connection = db_conn()
            query = '''SELECT * FROM visite'''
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
        Emplacement = self.ui.Emplacement.text()
        Lieu = self.ui.Lieu.text()
        Date_Debut_str = self.ui.Date_Debut.text()
        Date_Fin_str = self.ui.Date_Fin.text()
        Remarque = self.ui.Remarque.text()
        Organisme = self.ui.Organisme.text()
        FK_commission = self.ui.FK_commission.value()  # Récupérer la valeur du QSpinBox

        # Convertir les dates en objets datetime et extraire uniquement la date
        Date_Debut = datetime.strptime(
            Date_Debut_str, "%d/%m/%Y").date()
        Date_Fin = datetime.strptime(Date_Fin_str, "%d/%m/%Y").date()

        connection = db_conn()
        query = "INSERT INTO visite (emplacement,lieu, date_debut,date_fin,remarque,organisme,fk_commission) VALUES (%s, %s, %s, %s, %s, %s, %s)"
        try:
            with connection.cursor() as cursor:
                cursor.execute(query, (Emplacement, Lieu, Date_Debut, Date_Fin,
                                       Remarque, Organisme, FK_commission))
                connection.commit()
                print("Ajout réussi !")

                # Rafraîchir les données dans le tableau après l'ajout
                self.GET_DATA()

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
