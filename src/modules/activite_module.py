"""
Improved Activity (Activité) management module with modern UI
"""
from PyQt5.QtWidgets import (QApplication, QLineEdit, QComboBox, QLabel, 
                             QVBoxLayout, QHBoxLayout, QGroupBox, QGridLayout,
                             QWidget, QTabWidget, QTextEdit, QDateEdit, QTimeEdit)
from PyQt5.QtCore import Qt, QDate, QTime
from PyQt5.QtGui import QFont
import sys
from typing import Dict, Any, List
from src.ui.base_window import BaseWindow, ModernButton
from src.database.database_manager import ActiviteRepository
from config.config import Config

class ActiviteWindow(BaseWindow):
    """Enhanced Activity management window"""
    
    def __init__(self, parent=None):
        self.repository = ActiviteRepository()
        
        # Define columns for display
        columns = [
            'id_activite', 'nom_activite', 'type_activite', 'date_activite', 
            'heure_debut', 'heure_fin', 'lieu', 'description', 'statut'
        ]
        
        # Define searchable columns
        search_columns = ['nom_activite', 'type_activite', 'lieu', 'statut']
        
        super().__init__(
            "Gestion des Activités", 
            self.repository, 
            columns, 
            search_columns
        )
    
    def create_form(self) -> QWidget:
        """Create the activity form"""
        form_frame = QWidget()
        main_layout = QVBoxLayout(form_frame)
        
        # Create tab widget for form sections
        tab_widget = QTabWidget()
        
        # Basic information tab
        basic_tab = QWidget()
        basic_layout = QGridLayout(basic_tab)
        
        # Form fields
        self.id_input = QLineEdit()
        self.id_input.setPlaceholderText("ID (auto-généré)")
        self.id_input.setReadOnly(True)
        
        self.nom_input = QLineEdit()
        self.nom_input.setPlaceholderText("Nom de l'activité")
        
        self.type_combo = QComboBox()
        self.type_combo.setEditable(True)
        self.type_combo.addItems([
            "Séance plénière",
            "Réunion de commission",
            "Audition",
            "Conférence",
            "Séminaire",
            "Visite officielle",
            "Cérémonie",
            "Formation",
            "Réunion de bureau",
            "Autre"
        ])
        
        self.date_input = QDateEdit()
        self.date_input.setDate(QDate.currentDate())
        self.date_input.setCalendarPopup(True)
        
        self.heure_debut_input = QTimeEdit()
        self.heure_debut_input.setTime(QTime(9, 0))
        
        self.heure_fin_input = QTimeEdit()
        self.heure_fin_input.setTime(QTime(17, 0))
        
        self.lieu_input = QLineEdit()
        self.lieu_input.setPlaceholderText("Lieu de l'activité")
        
        self.description_input = QTextEdit()
        self.description_input.setPlaceholderText("Description de l'activité")
        self.description_input.setMaximumHeight(100)
        
        self.statut_combo = QComboBox()
        self.statut_combo.addItems([
            "Planifiée",
            "En cours",
            "Terminée",
            "Annulée",
            "Reportée"
        ])
        
        # Apply styling
        inputs = [
            self.id_input, self.nom_input, self.type_combo, 
            self.date_input, self.heure_debut_input, self.heure_fin_input,
            self.lieu_input, self.description_input, self.statut_combo
        ]
        
        for input_widget in inputs:
            input_widget.setStyleSheet(Config.INPUT_STYLE)
            if hasattr(input_widget, 'setMinimumHeight'):
                input_widget.setMinimumHeight(35)
        
        # Add fields to layout
        basic_layout.addWidget(QLabel("ID:"), 0, 0)
        basic_layout.addWidget(self.id_input, 0, 1)
        
        basic_layout.addWidget(QLabel("Nom:"), 1, 0)
        basic_layout.addWidget(self.nom_input, 1, 1)
        
        basic_layout.addWidget(QLabel("Type:"), 2, 0)
        basic_layout.addWidget(self.type_combo, 2, 1)
        
        basic_layout.addWidget(QLabel("Date:"), 3, 0)
        basic_layout.addWidget(self.date_input, 3, 1)
        
        basic_layout.addWidget(QLabel("Heure début:"), 4, 0)
        basic_layout.addWidget(self.heure_debut_input, 4, 1)
        
        basic_layout.addWidget(QLabel("Heure fin:"), 5, 0)
        basic_layout.addWidget(self.heure_fin_input, 5, 1)
        
        basic_layout.addWidget(QLabel("Lieu:"), 6, 0)
        basic_layout.addWidget(self.lieu_input, 6, 1)
        
        basic_layout.addWidget(QLabel("Description:"), 7, 0)
        basic_layout.addWidget(self.description_input, 7, 1)
        
        basic_layout.addWidget(QLabel("Statut:"), 8, 0)
        basic_layout.addWidget(self.statut_combo, 8, 1)
        
        tab_widget.addTab(basic_tab, "Informations de base")
        
        main_layout.addWidget(tab_widget)
        
        # Form buttons
        button_layout = QHBoxLayout()
        self.add_button = ModernButton("➕ Ajouter", 'success')
        self.update_button = ModernButton("✏️ Modifier", 'warning')
        self.clear_button = ModernButton("🗑️ Vider", 'secondary')
        self.fetch_button = ModernButton("🔍 Récupérer", 'info')
        
        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.update_button)
        button_layout.addWidget(self.clear_button)
        button_layout.addWidget(self.fetch_button)
        
        main_layout.addLayout(button_layout)
        main_layout.addStretch()
        
        # Connect additional buttons
        self.fetch_button.clicked.connect(self.fetch_record)
        
        return form_frame
    
    def populate_form(self, record: Dict[str, Any]):
        """Populate form with record data"""
        self.id_input.setText(str(record.get('id_activite', '')))
        self.nom_input.setText(record.get('nom_activite', ''))
        
        # Set combo box values
        type_activite = record.get('type_activite', '')
        index = self.type_combo.findText(type_activite)
        if index >= 0:
            self.type_combo.setCurrentIndex(index)
        else:
            self.type_combo.setCurrentText(type_activite)
        
        # Set date
        date_str = str(record.get('date_activite', ''))
        if date_str and date_str != 'None':
            try:
                date = QDate.fromString(date_str, "yyyy-MM-dd")
                if date.isValid():
                    self.date_input.setDate(date)
            except:
                pass
        
        # Set times
        heure_debut = str(record.get('heure_debut', ''))
        if heure_debut and heure_debut != 'None':
            try:
                time = QTime.fromString(heure_debut, "hh:mm:ss")
                if time.isValid():
                    self.heure_debut_input.setTime(time)
            except:
                pass
        
        heure_fin = str(record.get('heure_fin', ''))
        if heure_fin and heure_fin != 'None':
            try:
                time = QTime.fromString(heure_fin, "hh:mm:ss")
                if time.isValid():
                    self.heure_fin_input.setTime(time)
            except:
                pass
        
        self.lieu_input.setText(record.get('lieu', ''))
        self.description_input.setPlainText(record.get('description', ''))
        
        statut = record.get('statut', '')
        index = self.statut_combo.findText(statut)
        if index >= 0:
            self.statut_combo.setCurrentIndex(index)
    
    def get_form_data(self) -> Dict[str, Any]:
        """Get data from form"""
        data = {
            'nom_activite': self.nom_input.text().strip(),
            'type_activite': self.type_combo.currentText().strip(),
            'date_activite': self.date_input.date().toString("yyyy-MM-dd"),
            'heure_debut': self.heure_debut_input.time().toString("hh:mm:ss"),
            'heure_fin': self.heure_fin_input.time().toString("hh:mm:ss"),
            'lieu': self.lieu_input.text().strip(),
            'description': self.description_input.toPlainText().strip(),
            'statut': self.statut_combo.currentText().strip(),
        }
        
        # Validate required fields
        if not data['nom_activite']:
            from PyQt5.QtWidgets import QMessageBox
            QMessageBox.warning(self, "Attention", "Le nom de l'activité est obligatoire.")
            return {}
        
        return data
    
    def clear_form(self):
        """Clear form fields"""
        self.id_input.clear()
        self.nom_input.clear()
        self.type_combo.setCurrentIndex(0)
        self.date_input.setDate(QDate.currentDate())
        self.heure_debut_input.setTime(QTime(9, 0))
        self.heure_fin_input.setTime(QTime(17, 0))
        self.lieu_input.clear()
        self.description_input.clear()
        self.statut_combo.setCurrentIndex(0)
    
    def fetch_record(self):
        """Fetch record by ID"""
        id_text = self.id_input.text().strip()
        if not id_text:
            from PyQt5.QtWidgets import QMessageBox
            QMessageBox.warning(self, "Attention", "Veuillez saisir un ID.")
            return
        
        try:
            record_id = int(id_text)
            record = self.repository.get_by_id(record_id)
            
            if record:
                self.populate_form(record)
            else:
                from PyQt5.QtWidgets import QMessageBox
                QMessageBox.information(self, "Information", "Aucun enregistrement trouvé avec cet ID.")
        
        except ValueError:
            from PyQt5.QtWidgets import QMessageBox
            QMessageBox.warning(self, "Attention", "L'ID doit être un nombre.")
        except Exception as e:
            from PyQt5.QtWidgets import QMessageBox
            QMessageBox.critical(self, "Erreur", f"Erreur lors de la récupération: {str(e)}")

def main():
    app = QApplication(sys.argv)
    
    # Set application properties
    app.setApplicationName(Config.APP_TITLE)
    app.setApplicationVersion(Config.APP_VERSION)
    
    # Apply global font
    font = QFont(Config.FONT_FAMILY, Config.FONT_SIZE)
    app.setFont(font)
    
    # Create and show window
    window = ActiviteWindow()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()