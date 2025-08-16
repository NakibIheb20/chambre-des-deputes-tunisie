from connect_db import db_conn
import sys
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from PyQt5.QtWidgets import QMainWindow, QApplication, QTableWidgetItem, QMessageBox
from os import path
from PyQt5.uic import loadUiType

Ui_MainWindow = loadUiType(
    path.join(path.dirname(__file__), "interface_député.ui"))[0]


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
        query = "select * from depute"
        query2 = '''SELECT * FROM depute WHERE bloc= 'كتلة لينتصر الشعب' '''
        query3 = '''SELECT * FROM depute WHERE bloc='كتلة الأمانة و العمل' '''
        query4 = '''SELECT * FROM depute WHERE bloc= 'كتلة الأحرار' '''
        query5 = '''SELECT * FROM depute WHERE bloc='كتلة صوت الجمهورية' '''
        query6 = '''SELECT * FROM depute WHERE bloc='الكتلة الوطنية المستقلة' '''
        query7 = '''SELECT * FROM depute WHERE bloc='كتلة الخط الوطني السيادي' '''
        query8 = '''SELECT * FROM depute WHERE bloc='الكتلة الغير منتمين الى كتل' '''

        try:
            with connection.cursor() as cursor:
                cursor.execute(query)
                data = cursor.fetchall()
                self.ui.label_6.setText(str(len(data)))

            # Use a new cursor for the second query
            with connection.cursor() as cursor2:
                cursor2.execute(query2)
                data2 = cursor2.fetchall()
                self.ui.label_38.setText(str(len(data2)))
            with connection.cursor() as cursor3:
                cursor3.execute(query3)
                data3 = cursor3.fetchall()
                self.ui.label_36.setText(str(len(data3)))
            with connection.cursor() as cursor4:
                cursor4.execute(query4)
                data4 = cursor4.fetchall()
                self.ui.label_34.setText(str(len(data4)))
            with connection.cursor() as cursor5:
                cursor5.execute(query5)
                data5 = cursor5.fetchall()
                self.ui.label_19.setText(str(len(data5)))
            with connection.cursor() as cursor6:
                cursor6.execute(query6)
                data6 = cursor6.fetchall()
                self.ui.label_18.setText(str(len(data6)))
            with connection.cursor() as cursor7:
                cursor7.execute(query7)
                data7 = cursor7.fetchall()
                self.ui.label_7.setText(str(len(data7)))
            with connection.cursor() as cursor8:
                cursor8.execute(query8)
                data8 = cursor8.fetchall()
                self.ui.label_40.setText(str(len(data8)))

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
        depute_id = str(self.ui.id.text())

        connection = db_conn()
        query = "SELECT * FROM depute WHERE id_depute=%s"

        try:
            with connection.cursor() as cursor:
                cursor.execute(query, (depute_id,))
                data = cursor.fetchone()

                if data:
                    # Use indexing to access the values in data
                    self.ui.nom.setText(str(data[1]))
                    self.ui.matricule.setText(str(data[2]))
                    self.ui.bloc.setText(str(data[3]))
                    self.ui.gov.setText(str(data[4]))
                    self.ui.Circonscription_electorale.setText(str(data[5]))
                    self.ui.qualite.setText(str(data[6]))
                    self.ui.FK_commission.setText(str(data[7]))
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
        depute_id = self.ui.id.text()
        nom = self.ui.nom.text()
        matricule = self.ui.matricule.text()
        bloc = self.ui.bloc.text()
        gov = self.ui.gov.text()
        circonscription_electorale = self.ui.Circonscription_electorale.text()
        qualite = self.ui.qualite.text()
        FK_commission = self.ui.FK_commission.text()

        connection = db_conn()
        query = "UPDATE depute SET nom_depute=%s, matricule=%s, bloc=%s, gov=%s, circonscription_electorale=%s, qualite=%s, FK_commission=%s WHERE id_depute=%s"
        try:
            with connection.cursor() as cursor:
                cursor.execute(query, (nom, matricule, bloc, gov,
                               circonscription_electorale, qualite, FK_commission, depute_id))
                connection.commit()
                print("Mise à jour réussie !")

                row_number = self.ui.table.currentRow()
                self.ui.table.setItem(row_number, 1, QTableWidgetItem(nom))
                self.ui.table.setItem(
                    row_number, 2, QTableWidgetItem(matricule))
                self.ui.table.setItem(row_number, 3, QTableWidgetItem(bloc))
                self.ui.table.setItem(row_number, 4, QTableWidgetItem(gov))
                self.ui.table.setItem(
                    row_number, 5, QTableWidgetItem(circonscription_electorale))
                self.ui.table.setItem(row_number, 6, QTableWidgetItem(qualite))
                self.ui.table.setItem(
                    row_number, 7, QTableWidgetItem(FK_commission))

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

        depute_id = int(self.ui.table.item(selected_row, 0).text())

        connection = db_conn()
        query = "DELETE FROM depute WHERE id_depute = %s"
        try:
            with connection.cursor() as cursor:
                cursor.execute(query, (depute_id,))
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
        bloc = self.ui.bloc.text()
        gov = self.ui.gov.text()
        circonscription_electorale = self.ui.Circonscription_electorale.text()
        qualite = self.ui.qualite.text()
        FK_commission = self.ui.FK_commission.text()

        connection = db_conn()
        query = "INSERT INTO depute (nom_depute, matricule, bloc, gov, circonscription_electorale, qualite, FK_commission) VALUES (%s, %s, %s, %s, %s, %s, %s)"
        try:
            with connection.cursor() as cursor:
                cursor.execute(query, (nom, matricule, bloc, gov,
                               circonscription_electorale, qualite, FK_commission))
                connection.commit()
                print("Ajout réussi !")

                row_count = self.ui.table.rowCount()
                self.ui.table.insertRow(row_count)
                self.ui.table.setItem(
                    row_count, 0, QTableWidgetItem(str(cursor.lastrowid)))
                self.ui.table.setItem(row_count, 1, QTableWidgetItem(nom))
                self.ui.table.setItem(
                    row_count, 2, QTableWidgetItem(matricule))
                self.ui.table.setItem(row_count, 3, QTableWidgetItem(bloc))
                self.ui.table.setItem(row_count, 4, QTableWidgetItem(gov))
                self.ui.table.setItem(
                    row_count, 5, QTableWidgetItem(circonscription_electorale))
                self.ui.table.setItem(row_count, 6, QTableWidgetItem(qualite))
                self.ui.table.setItem(
                    row_count, 7, QTableWidgetItem(FK_commission))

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
