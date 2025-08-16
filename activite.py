
"""
    def on_add_button_clicked(self):
		nom = self.ui.nom.text()
		heure_debut = self.ui.heure_debut.text()
        heure_fin = self.ui.heure_fin.text()
        duree = self.ui.duree.text()
        sujet = self.ui.sujet.text()
        lieu = self.ui.qualite.text()
        active_type = self.ui.activite_type.text()
	    FK_commission = self.ui.FK_commission.text()
		FK_proposition = self.ui.FK_proposition.text()
		FK_audience = self.ui.FK_audience.text()
		FK_reunion = self.ui.FK_reunion.text()
		FK_discussion = self.ui.FK_discussion.text()

        connection = db_conn()
        query = "INSERT INTO activite (nom,heure_debut,heure_fin ,duree,sujet,lieu,active_type, FK_commission,FK_proposition,FK_audience,FK_reunion,FK_discussion) VALUES (%s, %s, %s, %s, %s, %s, %s,%s, %s, %s, %s, %s)"
        try:
            with connection.cursor() as cursor:
                cursor.execute(query, (nom, heure_debut, heure_fin, duree,
                               sujet, lieu, active_type,FK_commission,FK_proposition,FK_audience,FK_reunion,FK_discussion))
                connection.commit()
                print("Ajout réussi !")

                row_count = self.ui.table.rowCount()
                self.ui.table.insertRow(row_count)
                self.ui.table.setItem(
                    row_count, 0, QTableWidgetItem(str(cursor.lastrowid)))
                self.ui.table.setItem(row_count, 1, QTableWidgetItem(nom))
                self.ui.table.setItem(
                    row_count, 2, QTableWidgetItem(heure_debut))
                self.ui.table.setItem(row_count, 3, QTableWidgetItem(heure_fin))
                self.ui.table.setItem(row_count, 4, QTableWidgetItem(duree))
                self.ui.table.setItem(
                    row_count, 5, QTableWidgetItem(sujet))
                self.ui.table.setItem(row_count, 6, QTableWidgetItem(lieu))
                self.ui.table.setItem(
                    row_count, 7, QTableWidgetItem(active_type))
					                self.ui.table.setItem(
                    row_count, 8, QTableWidgetItem(FK_commission))
										                self.ui.table.setItem(
                    row_count, 9, QTableWidgetItem(FK_proposition))
															                self.ui.table.setItem(
                    row_count, 10, QTableWidgetItem(FK_audience))
																				                self.ui.table.setItem(
                    row_count, 11, QTableWidgetItem(FK_reunion))
																									                self.ui.table.setItem(
                    row_count, 12, QTableWidgetItem(FK_discussion))

        except Exception as e:
            print(f"Erreur lors de l'ajout des données : {e}")
            QMessageBox.critical(
                self, "Erreur", "Erreur lors de l'ajout des données.")

        finally:
            connection.close()
		"""
