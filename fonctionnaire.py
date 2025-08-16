from connect_db import db_conn
import sys
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from PyQt5.QtWidgets import QMainWindow, QApplication, QTableWidgetItem, QMessageBox
from os import path
from PyQt5.uic import loadUiType

Ui_MainWindow = loadUiType(
    path.join(path.dirname(__file__), "interface_fonctionnaire.ui"))[0]


class Main(QMainWindow):
    def __init__(self, parent=None):
        super(Main, self).__init__(parent)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Call GET_DATA initially to display the data in the table on startup
        self.GET_DATA()

        self.Handle_Buttons()

    def Handle_Buttons(self):
        self.ui.refresh_btn.clicked.connect(self.GET_DATA)
        self.ui.update_btn.clicked.connect(self.UPDATE_DATA)
        self.ui.delete_btn.clicked.connect(self.DELETE_DATA)
        self.ui.add_btn.clicked.connect(self.ADD_DATA)
        self.ui.recupere.clicked.connect(self.FETCH_DATA)

    def GET_DATA(self):
        connection = db_conn()
        query = '''SELECT * FROM fonctionnaire'''
        # query2 = '''SELECT * FROM depute WHERE bloc= 'الكتلة الوطنية من أجل الأصلاح و البناء' '''
        try:
            with connection.cursor() as cursor:
                cursor.execute(query)
                data = cursor.fetchall()
                self.ui.label_6.setText(str(len(data)))

            # Use a new cursor for the second query
            # with connection.cursor() as cursor2:
                # cursor2.execute(query2)
                # data2 = cursor2.fetchall()
                # self.ui.label_7.setText(str(len(data2)))

            self.ui.table.setRowCount(0)
            for row_number, row_data in enumerate(data):
                self.ui.table.insertRow(row_number)
                for column_number, data_item in enumerate(row_data):
                    item = QTableWidgetItem(str(data_item))
                    self.ui.table.setItem(row_number, column_number, item)
        except Exception as e:
            print(f"Erreur lors de la récupération des données : {e}")
        finally:
            connection.close()

    def FETCH_DATA(self):
        id_fonctionnaire = str(self.ui.id.text())

        connection = db_conn()
        query = "SELECT * FROM fonctionnaire WHERE id_fonctionnaire=%s"

        try:
            with connection.cursor() as cursor:
                cursor.execute(query, (id_fonctionnaire,))
                data = cursor.fetchone()

                if data:
                    # Use indexing to access the values in data
                    self.ui.nom.setText(str(data[1]))
                    self.ui.matricule.setText(str(data[2]))
                    self.ui.grade.setText(str(data[3]))
                    self.ui.service.setText(str(data[4]))
                    self.ui.direction.setText(str(data[5]))
                    self.ui.structure.setText(str(data[6]))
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
        id_fonctionnaire = self.ui.id.text()
        nom = self.ui.nom.text()
        matricule = self.ui.matricule.text()
        grade = self.ui.grade.text()
        service = self.ui.service.text()
        direction = self.ui.direction.text()
        structure = self.ui.structure.text()

        connection = db_conn()
        query = "UPDATE fonctionnaire SET nom_fonctionnaire=%s, matricule=%s, grade=%s, service=%s, direction=%s, structure=%s WHERE id_fonctionnaire=%s"
        try:
            with connection.cursor() as cursor:
                cursor.execute(query, (nom, matricule, grade, service,
                               direction, structure, id_fonctionnaire))
                connection.commit()
                print("Mise à jour réussie !")

                row_number = self.ui.table.currentRow()
                self.ui.table.setItem(row_number, 1, QTableWidgetItem(nom))
                self.ui.table.setItem(
                    row_number, 2, QTableWidgetItem(matricule))
                self.ui.table.setItem(row_number, 3, QTableWidgetItem(grade))
                self.ui.table.setItem(row_number, 4, QTableWidgetItem(service))
                self.ui.table.setItem(
                    row_number, 5, QTableWidgetItem(direction))
                self.ui.table.setItem(
                    row_number, 6, QTableWidgetItem(structure))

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

        id_fonctionnaire = int(self.ui.table.item(selected_row, 0).text())

        connection = db_conn()
        query = "DELETE FROM fonctionnaire WHERE id_fonctionnaire = %s"
        try:
            with connection.cursor() as cursor:
                cursor.execute(query, (id_fonctionnaire,))
                connection.commit()
                print("Suppression réussie !")
                self.ui.table.removeRow(selected_row)

        except Exception as e:
            print(f"Erreur lors de la suppression des données : {e}")
            QMessageBox.critical(
                self, "Erreur", "Erreur lors de la suppression des données.")

        finally:
            connection.close()

    def ADD_DATA(self):
        nom = self.ui.nom.text()
        matricule = self.ui.matricule.text()
        grade = self.ui.grade.text()
        service = self.ui.service.text()
        direction = self.ui.direction.text()
        structure = self.ui.structure.text()

        connection = db_conn()
        query = "INSERT INTO fonctionnaire (nom_fonctionnaire, matricule, grade,service,direction,structure) VALUES (%s, %s, %s, %s, %s, %s)"
        try:
            with connection.cursor() as cursor:
                cursor.execute(query, (nom, matricule, grade, service,
                               direction, structure))
                connection.commit()
                print("Ajout réussi !")

                row_count = self.ui.table.rowCount()
                self.ui.table.insertRow(row_count)
                self.ui.table.setItem(
                    row_count, 0, QTableWidgetItem(str(cursor.lastrowid)))
                self.ui.table.setItem(row_count, 1, QTableWidgetItem(nom))
                self.ui.table.setItem(
                    row_count, 2, QTableWidgetItem(matricule))
                self.ui.table.setItem(row_count, 3, QTableWidgetItem(grade))
                self.ui.table.setItem(row_count, 4, QTableWidgetItem(service))
                self.ui.table.setItem(
                    row_count, 5, QTableWidgetItem(direction))
                self.ui.table.setItem(
                    row_count, 6, QTableWidgetItem(structure))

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
