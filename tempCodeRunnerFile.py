from connect_db import db_conn
import sys
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from PyQt5.QtWidgets import QMainWindow, QApplication, QTableWidgetItem, QMessageBox
from os import path
from PyQt5.uic import loadUiType

Ui_MainWindow = loadUiType(
    path.join(path.dirname(__file__), "interface_commission.ui"))[0]


class Main(QMainWindow):
    def __init__(self, parent=None):
        super(Main, self).__init__(parent)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.GET_DATA()

        self.ui.refresh_btn.clicked.connect(self.GET_DATA)

    def GET_DATA(self):
        try:
            connection = db_conn()
            query = '''SELECT * FROM commission'''
            with connection.cursor() as cursor:
                cursor.execute(query)
                data = cursor.fetchall()
                self.ui.label_6.setText(str(len(data)))

            # Use a new cursor for each query to get the results
            # Avoid combining queries with UNION for simplicity
            self.ui.table.setRowCount(0)
            for row_number, row_data in enumerate(data):
                self.ui.table.insertRow(row_number)
                for column_number, data_item in enumerate(row_data):
                    item = QTableWidgetItem(str(data_item))
                    self.ui.table.setItem(row_number, column_number, item)

            # Additional queries for labels
            label_queries = [
                '''SELECT nom_depute FROM depute join commission ON depute.FK_commission = commission.id_commission WHERE qualite= 'رئيس لجنة لجنة التخطيط الاستراتيجي و التنمية المستدامةو النقل و البنية التحتية و التهيئة العمرانية' ''',
                '''SELECT nom_depute FROM depute join commission ON depute.FK_commission = commission.id_commissionWHERE qualite= 'رئيس لجنة التشريع العام' ''',
                '''SELECT nom_depute FROM depute join commission ON depute.FK_commission = commission.id_commission WHERE qualite= 'رئيس لجنة الحقوق و الحريات' ''',
                '''SELECT nom_depute FROM depute join commission ON depute.FK_commission = commission.id_commission WHERE qualite= 'رئيس لجنة الميزانية' ''',
                '''SELECT nom_depute FROM depute join commission ON depute.FK_commission = commission.id_commission WHERE qualite= ' رئيس لجنة الصناعة والتجارة والثروات الطبيعية والطاقة والبيئة' ''',
                '''SELECT nom_depute FROM depute join commission ON depute.FK_commission = commission.id_commission WHERE qualite= 'رئيس لجنة العلاقات الخارجية والتعاون الدولي وشؤون التونسيين بالخارج والهجرة' ''',
                '''SELECT nom_depute FROM depute join commission ON depute.FK_commission = commission.id_commission WHERE qualite= ' رئيس لجنة الصناعة والتجارة والثروات الطبيعية والطاقة والبيئة' ''',
                '''SELECT nom_depute FROM depute join commission ON depute.FK_commission = commission.id_commission WHERE qualite= 'رئيس لجنة السياحة والثقافة والخدمات والصناعات التقليدية' ''',
                '''SELECT nom_depute FROM depute join commission ON depute.FK_commission = commission.id_commission WHERE qualite= 'رئيس لجنة الصحة وشؤون المرأة والأسرة والشؤون الإجتماعية وذوي الإعاقة' ''',
                '''SELECT nom_depute FROM depute join commission ON depute.FK_commission = commission.id_commission WHERE qualite= ' رئيس لجنة التربية والتكوين المهني والبحث العلمي والشباب والرياضة' ''',
                '''SELECT nom_depute FROM depute join commission ON depute.FK_commission = commission.id_commission WHERE qualite= 'رئيس لجنة تنظيم الإدارة وتطويرها والرقمنة والحوكمة ومكافحة الفساد' ''',
                '''SELECT nom_depute FROM depute join commission ON depute.FK_commission = commission.id_commission WHERE qualite= 'رئيس لجنة الدفاع والأمن والقوات الحاملة للسلاح' ''',
                '''SELECT nom_depute FROM depute join commission ON depute.FK_commission = commission.id_commission WHERE qualite= 'رئيس لجنة النظام الداخلي والقوانين الإنتخابية والقوانين البرلمانية والوظيفة الإنتخابية' '''
            ]

            label_widgets = [self.ui.label_38, self.ui.label_36,
                             self.ui.label_34, self.ui.label_8,
                             self.ui.label_19,
                             self.ui.label_18,
                             self.ui.label_7,
                             self.ui.label_9,
                             self.ui.label_25,
                             self.ui.label_26,
                             self.ui.label_27,
                             self.ui.label_28,
                             self.ui.label_29]
            for label_query, label_widget in zip(label_queries, label_widgets):
                with connection.cursor() as cursor:
                    cursor.execute(label_query)
                    label_data = cursor.fetchone()
                    if label_data is not None and label_data[0] is not None:
                        label_widget.setText(str(label_data[0]))
                    else:
                        label_widget.setText("N/A")

        except Exception as e:
            QMessageBox.warning(
                self, "Erreur", f"Erreur lors de la récupération des données : {e}")
        finally:
            connection.close()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Main()
    window.show()
    sys.exit(app.exec_())
