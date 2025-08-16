from connect_db import db_conn
import sys
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from PyQt5.QtWidgets import QMainWindow, QApplication, QTableWidgetItem, QMessageBox
from os import path
from PyQt5.uic import loadUiType

Ui_MainWindow = loadUiType(
    path.join(path.dirname(__file__), "interface_proposition.ui"))[0]


class Main(QMainWindow):
    def __init__(self, parent=None):
        super(Main, self).__init__(parent)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.GET_DATA()

        self.ui.refresh_btn.clicked.connect(self.GET_DATA)
        self.ui.add_btn.clicked.connect(self.ADD_DATA)
        self.ui.recupere.clicked.connect(self.FETCH_DATA)
        self.ui.update_btn.clicked.connect(self.UPDATE_DATA)
        self.ui.delete_btn.clicked.connect(self.DELETE_DATA)

    def GET_DATA(self):
        try:
            connection = db_conn()
            query = '''SELECT * FROM proposition'''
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
        sujet = self.ui.nom.text()
        etape = self.ui.matricule.text()
        type_projet = self.ui.bloc.text()
        categorie = self.ui.gov.text()
        FK_commission = self.ui.FK_commission.text()

        # Check if all input fields are filled
        if not sujet or not etape or not type_projet or not categorie or not FK_commission:
            QMessageBox.warning(
                self, "Erreur", "Veuillez remplir tous les champs.")
            return

        connection = db_conn()
        query = "INSERT INTO proposition (sujet, etape, type_projet, categorie, FK_commission) VALUES (%s, %s, %s, %s, %s)"
        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    query, (sujet, etape, type_projet, categorie, FK_commission))
                connection.commit()
                print("Ajout réussi !")

                row_count = self.ui.table.rowCount()
                self.ui.table.insertRow(row_count)
                self.ui.table.setItem(
                    row_count, 0, QTableWidgetItem(str(cursor.lastrowid)))
                self.ui.table.setItem(row_count, 1, QTableWidgetItem(sujet))
                self.ui.table.setItem(row_count, 2, QTableWidgetItem(etape))
                self.ui.table.setItem(
                    row_count, 3, QTableWidgetItem(type_projet))
                self.ui.table.setItem(
                    row_count, 4, QTableWidgetItem(categorie))
                self.ui.table.setItem(
                    row_count, 5, QTableWidgetItem(FK_commission))

        except Exception as e:
            print(f"Erreur lors de l'ajout des données : {e}")
            QMessageBox.critical(
                self, "Erreur", "Erreur lors de l'ajout des données.")

        finally:
            connection.close()

    def FETCH_DATA(self):
        num_projet = str(self.ui.num_projet.text())
        connection = db_conn()
        query = "SELECT * FROM proposition WHERE num_projet=%s"

        try:
            with connection.cursor() as cursor:
                cursor.execute(query, (num_projet,))
                data = cursor.fetchone()

                if data:
                    # Use indexing to access the values in data
                    # Assuming sujet is the second column (index 1)
                    self.ui.sujet.setText(str(data[1]))
                    # Assuming etape is the third column (index 2)
                    self.ui.etape.setText(str(data[2]))
                    # Assuming categorie is the fourth column (index 3)
                    self.ui.categorie.setText(str(data[3]))
                    # Assuming type_projet is the fifth column (index 4)
                    self.ui.type_projet.setText(str(data[4]))
                    # Assuming FK_commission is the sixth column (index 5)
                    self.ui.FK_commission.setText(str(data[5]))
                else:
                    # If no data found for the provided ID, show an error message
                    QMessageBox.warning(
                        self, "Données non trouvées", "Aucune donnée trouvée pour l'ID spécifié.")

        except Exception as e:
            print(f"Erreur lors de la récupération des données : {e}")
            QMessageBox.critical(
                self, "Erreur", "Erreur lors de la récupération des données.")

        finally:
            connection.close()

    def UPDATE_DATA(self):
        num_projet = self.ui.num_projet.text()
        sujet = self.ui.sujet.text()
        etape = self.ui.etape.text()
        categorie = self.ui.categorie.text()
        type_projet = self.ui.type_projet.text()
        FK_commission = self.ui.FK_commission.text()

        connection = db_conn()
        query = "UPDATE proposition SET sujet=%s, etape=%s, categorie=%s, type_projet=%s, FK_commission=%s WHERE num_projet=%s"
        try:
            with connection.cursor() as cursor:
                cursor.execute(query, (sujet, etape, categorie,
                               type_projet, FK_commission, num_projet))
                connection.commit()
                print("Mise à jour réussie !")

                row_number = self.ui.table.currentRow()
                self.ui.table.setItem(row_number, 1, QTableWidgetItem(sujet))
                self.ui.table.setItem(row_number, 2, QTableWidgetItem(etape))
                self.ui.table.setItem(
                    row_number, 3, QTableWidgetItem(categorie))
                self.ui.table.setItem(
                    row_number, 4, QTableWidgetItem(type_projet))
                self.ui.table.setItem(
                    row_number, 5, QTableWidgetItem(FK_commission))
                self.ui.table.setItem(
                    row_number, 6, QTableWidgetItem(num_projet))

        except Exception as e:
            print(f"Erreur lors de la mise à jour des données : {e}")
            QMessageBox.critical(
                self, "Erreur", "Erreur lors de la mise à jour des données.")

        finally:
            connection.close()

    def DELETE_DATA(self):
        selected_row = self.ui.table.currentRow()
        if selected_row == -1:
            return

        num_projet = int(self.ui.table.item(selected_row, 0).text())

        connection = db_conn()
        query = "DELETE FROM proposition WHERE num_projet = %s"
        try:
            with connection.cursor() as cursor:
                cursor.execute(query, (num_projet,))
                connection.commit()
                print("Suppression réussie !")
                self.ui.table.removeRow(selected_row)

        except Exception as e:
            print(f"Erreur lors de la suppression des données : {e}")
            QMessageBox.critical(
                self, "Erreur", "Erreur lors de la suppression des données.")

        finally:
            connection.close()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Main()
    window.show()
    sys.exit(app.exec_())
