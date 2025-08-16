"""
Improved Civil Servant (Fonctionnaire) management module
"""
from PyQt5.QtWidgets import (QApplication, QLineEdit, QComboBox, QLabel, 
                             QVBoxLayout, QHBoxLayout, QGroupBox, QGridLayout,
                             QWidget, QTabWidget)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
import sys
from typing import Dict, Any, List
from src.ui.base_window import BaseWindow, ModernButton
from src.database.database_manager import FonctionnaireRepository
from config.config import Config

class FonctionnaireWindow(BaseWindow):
    """Enhanced Civil Servant management window"""
    
    def __init__(self, parent=None):
        self.repository = FonctionnaireRepository()
        
        # Define columns for display
        columns = [
            'id_fonctionnaire', 'nom_fonctionnaire', 'matricule', 
            'grade', 'service', 'direction', 'structure'
        ]
        
        # Define searchable columns
        search_columns = ['nom_fonctionnaire', 'grade', 'service', 'direction']
        
        super().__init__(
            "Gestion des Fonctionnaires", 
            self.repository, 
            columns, 
            search_columns
        )
    
    def create_form(self) -> QWidget:
        """Create the civil servant form"""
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
        self.nom_input.setPlaceholderText("Nom complet du fonctionnaire")
        
        self.matricule_input = QLineEdit()
        self.matricule_input.setPlaceholderText("Matricule")
        
        self.grade_combo = QComboBox()
        self.grade_combo.setEditable(True)
        self.grade_combo.addItems([
            "Directeur Général",
            "Directeur",
            "Sous-directeur",
            "Chef de service",
            "Attaché d'administration",
            "Secrétaire d'administration",
            "Agent d'administration",
            "Conseiller",
            "Conseiller principal",
            "Ingénieur",
            "Ingénieur principal",
            "Technicien",
            "Technicien supérieur"
        ])
        
        self.service_input = QLineEdit()
        self.service_input.setPlaceholderText("Service")
        
        self.direction_combo = QComboBox()
        self.direction_combo.setEditable(True)
        self.direction_combo.addItems([
            "Direction Générale",
            "Direction Administrative et Financière",
            "Direction des Ressources Humaines",
            "Direction Juridique",
            "Direction de la Communication",
            "Direction des Systèmes d'Information",
            "Direction des Affaires Parlementaires",
            "Direction de la Sécurité",
            "Direction de la Maintenance",
            "Direction des Relations Publiques"
        ])
        
        self.structure_input = QLineEdit()
        self.structure_input.setPlaceholderText("Structure")
        
        # Apply styling
        inputs = [
            self.id_input, self.nom_input, self.matricule_input, 
            self.grade_combo, self.service_input, self.direction_combo,
            self.structure_input
        ]
        
        for input_widget in inputs:
            input_widget.setStyleSheet(Config.INPUT_STYLE)
            input_widget.setMinimumHeight(35)
        
        # Add fields to layout
        basic_layout.addWidget(QLabel("ID:"), 0, 0)
        basic_layout.addWidget(self.id_input, 0, 1)
        
        basic_layout.addWidget(QLabel("Nom:"), 1, 0)
        basic_layout.addWidget(self.nom_input, 1, 1)
        
        basic_layout.addWidget(QLabel("Matricule:"), 2, 0)
        basic_layout.addWidget(self.matricule_input, 2, 1)
        
        basic_layout.addWidget(QLabel("Grade:"), 3, 0)
        basic_layout.addWidget(self.grade_combo, 3, 1)
        
        basic_layout.addWidget(QLabel("Service:"), 4, 0)
        basic_layout.addWidget(self.service_input, 4, 1)
        
        basic_layout.addWidget(QLabel("Direction:"), 5, 0)
        basic_layout.addWidget(self.direction_combo, 5, 1)
        
        basic_layout.addWidget(QLabel("Structure:"), 6, 0)
        basic_layout.addWidget(self.structure_input, 6, 1)
        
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
        self.id_input.setText(str(record.get('id_fonctionnaire', '')))
        self.nom_input.setText(record.get('nom_fonctionnaire', ''))
        self.matricule_input.setText(record.get('matricule', ''))
        
        # Set combo box values
        grade = record.get('grade', '')
        index = self.grade_combo.findText(grade)
        if index >= 0:
            self.grade_combo.setCurrentIndex(index)
        else:
            self.grade_combo.setCurrentText(grade)
        
        self.service_input.setText(record.get('service', ''))
        
        direction = record.get('direction', '')
        index = self.direction_combo.findText(direction)
        if index >= 0:
            self.direction_combo.setCurrentIndex(index)
        else:
            self.direction_combo.setCurrentText(direction)
        
        self.structure_input.setText(record.get('structure', ''))
    
    def get_form_data(self) -> Dict[str, Any]:
        """Get data from form"""
        data = {
            'nom_fonctionnaire': self.nom_input.text().strip(),
            'matricule': self.matricule_input.text().strip(),
            'grade': self.grade_combo.currentText().strip(),
            'service': self.service_input.text().strip(),
            'direction': self.direction_combo.currentText().strip(),
            'structure': self.structure_input.text().strip(),
        }
        
        # Validate required fields
        if not data['nom_fonctionnaire']:
            from PyQt5.QtWidgets import QMessageBox
            QMessageBox.warning(self, "Attention", "Le nom du fonctionnaire est obligatoire.")
            return {}
        
        return data
    
    def clear_form(self):
        """Clear form fields"""
        self.id_input.clear()
        self.nom_input.clear()
        self.matricule_input.clear()
        self.grade_combo.setCurrentIndex(0)
        self.service_input.clear()
        self.direction_combo.setCurrentIndex(0)
        self.structure_input.clear()
    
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
    window = FonctionnaireWindow()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()