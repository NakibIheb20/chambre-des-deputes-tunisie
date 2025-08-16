"""
Improved Commission management module with modern UI
"""
from PyQt5.QtWidgets import (QApplication, QLineEdit, QComboBox, QLabel, 
                             QVBoxLayout, QHBoxLayout, QGroupBox, QGridLayout,
                             QWidget, QTabWidget, QTextEdit)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
import sys
from typing import Dict, Any, List
from src.ui.base_window import BaseWindow, ModernButton
from src.database.database_manager import CommissionRepository
from config.config import Config

class CommissionStatsWidget(QWidget):
    """Widget for displaying commission statistics"""
    
    def __init__(self, repository: CommissionRepository, parent=None):
        super().__init__(parent)
        self.repository = repository
        self.setup_ui()
        self.load_statistics()
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # Title
        title = QLabel("Statistiques des Commissions")
        title.setStyleSheet(f"""
            QLabel {{
                font-size: 16pt;
                font-weight: bold;
                color: {Config.COLORS['primary']};
                padding: 10px 0;
            }}
        """)
        layout.addWidget(title)
        
        # Statistics grid
        stats_layout = QGridLayout()
        
        # Total commissions
        self.total_label = QLabel("0")
        self.total_label.setStyleSheet(self.get_stat_style(Config.COLORS['primary']))
        stats_layout.addWidget(QLabel("Total des Commissions:"), 0, 0)
        stats_layout.addWidget(self.total_label, 0, 1)
        
        # Active presidents
        self.presidents_label = QLabel("0")
        self.presidents_label.setStyleSheet(self.get_stat_style(Config.COLORS['success']))
        stats_layout.addWidget(QLabel("Présidents Actifs:"), 1, 0)
        stats_layout.addWidget(self.presidents_label, 1, 1)
        
        layout.addLayout(stats_layout)
        
        # Presidents list
        presidents_group = QGroupBox("Présidents des Commissions")
        presidents_layout = QVBoxLayout(presidents_group)
        
        self.presidents_list = QTextEdit()
        self.presidents_list.setReadOnly(True)
        self.presidents_list.setMaximumHeight(200)
        self.presidents_list.setStyleSheet(Config.INPUT_STYLE)
        presidents_layout.addWidget(self.presidents_list)
        
        layout.addWidget(presidents_group)
        layout.addStretch()
    
    def get_stat_style(self, color: str) -> str:
        return f"""
            QLabel {{
                font-size: 20pt;
                font-weight: bold;
                color: {color};
                background-color: {Config.COLORS['light']};
                padding: 8px;
                border-radius: 5px;
                border: 2px solid {color};
            }}
        """
    
    def load_statistics(self):
        """Load and display statistics"""
        try:
            # Get total count
            total = self.repository.count()
            self.total_label.setText(str(total))
            
            # Get commission presidents
            presidents = self.repository.get_commission_presidents()
            self.presidents_label.setText(str(len(presidents)))
            
            # Display presidents list
            presidents_text = ""
            for president in presidents:
                commission = president.get('nom_commission', 'N/A')
                deputy = president.get('nom_depute', 'Vacant')
                presidents_text += f"• {commission}: {deputy}\n"
            
            self.presidents_list.setPlainText(presidents_text)
            
        except Exception as e:
            print(f"Error loading commission statistics: {e}")

class CommissionWindow(BaseWindow):
    """Enhanced Commission management window"""
    
    def __init__(self, parent=None):
        self.repository = CommissionRepository()
        
        # Define columns for display
        columns = [
            'id_commission', 'nom_commission', 'description', 'date_creation'
        ]
        
        # Define searchable columns
        search_columns = ['nom_commission', 'description']
        
        super().__init__(
            "Gestion des Commissions", 
            self.repository, 
            columns, 
            search_columns
        )
        
        # Add statistics tab
        self.add_statistics_tab()
    
    def create_form(self) -> QWidget:
        """Create the commission form"""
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
        self.nom_input.setPlaceholderText("Nom de la commission")
        
        self.description_input = QTextEdit()
        self.description_input.setPlaceholderText("Description de la commission")
        self.description_input.setMaximumHeight(100)
        
        self.date_creation_input = QLineEdit()
        self.date_creation_input.setPlaceholderText("Date de création (YYYY-MM-DD)")
        
        # Apply styling
        inputs = [
            self.id_input, self.nom_input, self.description_input, 
            self.date_creation_input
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
        
        basic_layout.addWidget(QLabel("Description:"), 2, 0)
        basic_layout.addWidget(self.description_input, 2, 1)
        
        basic_layout.addWidget(QLabel("Date de création:"), 3, 0)
        basic_layout.addWidget(self.date_creation_input, 3, 1)
        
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
    
    def add_statistics_tab(self):
        """Add statistics tab to the main window"""
        # Get the central widget and its layout
        central_widget = self.centralWidget()
        main_layout = central_widget.layout()
        
        # Find the splitter and replace it with a tab widget
        for i in range(main_layout.count()):
            item = main_layout.itemAt(i)
            if hasattr(item.widget(), 'setSizes'):  # This is our splitter
                splitter = item.widget()
                main_layout.removeWidget(splitter)
                
                # Create tab widget
                tab_widget = QTabWidget()
                
                # Add main tab with splitter
                main_tab = QWidget()
                main_tab_layout = QVBoxLayout(main_tab)
                main_tab_layout.addWidget(splitter)
                tab_widget.addTab(main_tab, "Gestion")
                
                # Add statistics tab
                stats_widget = CommissionStatsWidget(self.repository)
                tab_widget.addTab(stats_widget, "Statistiques")
                
                main_layout.insertWidget(i, tab_widget)
                break
    
    def populate_form(self, record: Dict[str, Any]):
        """Populate form with record data"""
        self.id_input.setText(str(record.get('id_commission', '')))
        self.nom_input.setText(record.get('nom_commission', ''))
        self.description_input.setPlainText(record.get('description', ''))
        self.date_creation_input.setText(str(record.get('date_creation', '')))
    
    def get_form_data(self) -> Dict[str, Any]:
        """Get data from form"""
        data = {
            'nom_commission': self.nom_input.text().strip(),
            'description': self.description_input.toPlainText().strip(),
            'date_creation': self.date_creation_input.text().strip() or None,
        }
        
        # Validate required fields
        if not data['nom_commission']:
            from PyQt5.QtWidgets import QMessageBox
            QMessageBox.warning(self, "Attention", "Le nom de la commission est obligatoire.")
            return {}
        
        return data
    
    def clear_form(self):
        """Clear form fields"""
        self.id_input.clear()
        self.nom_input.clear()
        self.description_input.clear()
        self.date_creation_input.clear()
    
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
    window = CommissionWindow()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()