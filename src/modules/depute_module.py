"""
Improved Deputy (Député) management module with modern UI and enhanced functionality
"""
from PyQt5.QtWidgets import (QApplication, QLineEdit, QComboBox, QLabel, 
                             QVBoxLayout, QHBoxLayout, QGroupBox, QGridLayout,
                             QWidget, QTabWidget, QPushButton)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
import sys
from typing import Dict, Any, List
from src.ui.base_window import BaseWindow, ModernButton
from src.database.database_manager import DeputeRepository
from config.config import Config
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

class StatisticsWidget(QWidget):
    """Widget for displaying deputy statistics"""
    
    def __init__(self, repository: DeputeRepository, parent=None):
        super().__init__(parent)
        self.repository = repository
        self.setup_ui()
        self.load_statistics()
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # Title
        title = QLabel("Statistiques des Députés")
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
        
        # Total deputies
        self.total_label = QLabel("0")
        self.total_label.setStyleSheet(self.get_stat_style(Config.COLORS['primary']))
        stats_layout.addWidget(QLabel("Total des Députés:"), 0, 0)
        stats_layout.addWidget(self.total_label, 0, 1)
        
        layout.addLayout(stats_layout)
        
        # Chart
        self.figure = Figure(figsize=(10, 6))
        self.canvas = FigureCanvas(self.figure)
        layout.addWidget(self.canvas)
        
        layout.addStretch()
    
    def get_stat_style(self, color: str) -> str:
        return f"""
            QLabel {{
                font-size: 24pt;
                font-weight: bold;
                color: {color};
                background-color: {Config.COLORS['light']};
                padding: 10px;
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
            
            # Get bloc statistics
            bloc_stats = self.repository.get_bloc_statistics()
            self.create_chart(bloc_stats)
            
        except Exception as e:
            print(f"Error loading statistics: {e}")
    
    def create_chart(self, bloc_stats: Dict[str, int]):
        """Create bloc distribution chart"""
        self.figure.clear()
        
        if not bloc_stats:
            return
        
        ax = self.figure.add_subplot(111)
        
        # Prepare data
        blocs = list(bloc_stats.keys())
        counts = list(bloc_stats.values())
        
        # Create bar chart
        bars = ax.bar(range(len(blocs)), counts, color=Config.COLORS['primary'])
        
        # Customize chart
        ax.set_xlabel('Blocs Politiques')
        ax.set_ylabel('Nombre de Députés')
        ax.set_title('Distribution des Députés par Bloc')
        ax.set_xticks(range(len(blocs)))
        ax.set_xticklabels(blocs, rotation=45, ha='right')
        
        # Add value labels on bars
        for bar, count in zip(bars, counts):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                   str(count), ha='center', va='bottom')
        
        self.figure.tight_layout()
        self.canvas.draw()

class DeputeWindow(BaseWindow):
    """Enhanced Deputy management window"""
    
    def __init__(self, parent=None):
        self.repository = DeputeRepository()
        
        # Define columns for display
        columns = [
            'id_depute', 'nom_depute', 'matricule', 'bloc', 
            'gov', 'circonscription_electorale', 'qualite', 'fk_commission'
        ]
        
        # Define searchable columns
        search_columns = ['nom_depute', 'bloc', 'gov', 'qualite']
        
        super().__init__(
            "Gestion des Députés", 
            self.repository, 
            columns, 
            search_columns
        )
        
        # Add statistics tab
        self.add_statistics_tab()
    
    def create_form(self) -> QWidget:
        """Create the deputy form"""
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
        self.nom_input.setPlaceholderText("Nom complet du député")
        
        self.matricule_input = QLineEdit()
        self.matricule_input.setPlaceholderText("Matricule")
        
        self.bloc_combo = QComboBox()
        self.bloc_combo.setEditable(True)
        self.bloc_combo.addItems([
            "كتلة لينتصر الشعب",
            "كتلة الأمانة و العمل", 
            "كتلة الأحرار",
            "كتلة صوت الجمهورية",
            "الكتلة الوطنية المستقلة",
            "كتلة الخط الوطني السيادي",
            "الكتلة الغير منتمين الى كتل"
        ])
        
        self.gov_input = QLineEdit()
        self.gov_input.setPlaceholderText("Gouvernorat")
        
        self.circonscription_input = QLineEdit()
        self.circonscription_input.setPlaceholderText("Circonscription électorale")
        
        self.qualite_combo = QComboBox()
        self.qualite_combo.setEditable(True)
        self.qualite_combo.addItems([
            "نائب",
            "رئيس لجنة التشريع العام",
            "رئيس لجنة الحقوق و الحريات",
            "رئيس لجنة الصناعة والتجارة والثروات الطبيعية والطاقة والبيئة",
            "رئيس لجنة المالية والميزانية",
            "رئيس لجنة القلاحة و الأمن الغذائي و المائي و الصيد البحري",
            "رئيس لجنة العلاقات الخارجية والتعاون الدولي وشؤون التونسيين بالخارج والهجرة",
            "رئيس لجنة السياحة والثقافة والخدمات والصناعات التقليدية",
            "رئيس لجنة الصحة وشؤون المرأة والأسرة والشؤون الإجتماعية وذوي الإعاقة",
            "رئيس لجنة التربية والتكوين المهني والبحث العلمي والشباب والرياضة",
            "رئيس لجنة تنظيم الإدارة وتطويرها والرقمنة والحوكمة ومكافحة الفساد",
            "رئيس لجنة الدفاع والأمن والقوات الحاملة للسلاح",
            "رئيس لجنة النظام الداخلي والقوانين الإنتخابية والقوانين البرلمانية والوظيفة الإنتخابية"
        ])
        
        self.commission_input = QLineEdit()
        self.commission_input.setPlaceholderText("ID Commission")
        
        # Apply styling
        inputs = [
            self.id_input, self.nom_input, self.matricule_input, 
            self.bloc_combo, self.gov_input, self.circonscription_input,
            self.qualite_combo, self.commission_input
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
        
        basic_layout.addWidget(QLabel("Bloc:"), 3, 0)
        basic_layout.addWidget(self.bloc_combo, 3, 1)
        
        basic_layout.addWidget(QLabel("Gouvernorat:"), 4, 0)
        basic_layout.addWidget(self.gov_input, 4, 1)
        
        basic_layout.addWidget(QLabel("Circonscription:"), 5, 0)
        basic_layout.addWidget(self.circonscription_input, 5, 1)
        
        basic_layout.addWidget(QLabel("Qualité:"), 6, 0)
        basic_layout.addWidget(self.qualite_combo, 6, 1)
        
        basic_layout.addWidget(QLabel("Commission:"), 7, 0)
        basic_layout.addWidget(self.commission_input, 7, 1)
        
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
                stats_widget = StatisticsWidget(self.repository)
                tab_widget.addTab(stats_widget, "Statistiques")
                
                main_layout.insertWidget(i, tab_widget)
                break
    
    def populate_form(self, record: Dict[str, Any]):
        """Populate form with record data"""
        self.id_input.setText(str(record.get('id_depute', '')))
        self.nom_input.setText(record.get('nom_depute', ''))
        self.matricule_input.setText(record.get('matricule', ''))
        
        # Set combo box values
        bloc = record.get('bloc', '')
        index = self.bloc_combo.findText(bloc)
        if index >= 0:
            self.bloc_combo.setCurrentIndex(index)
        else:
            self.bloc_combo.setCurrentText(bloc)
        
        self.gov_input.setText(record.get('gov', ''))
        self.circonscription_input.setText(record.get('circonscription_electorale', ''))
        
        qualite = record.get('qualite', '')
        index = self.qualite_combo.findText(qualite)
        if index >= 0:
            self.qualite_combo.setCurrentIndex(index)
        else:
            self.qualite_combo.setCurrentText(qualite)
        
        self.commission_input.setText(str(record.get('fk_commission', '')))
    
    def get_form_data(self) -> Dict[str, Any]:
        """Get data from form"""
        data = {
            'nom_depute': self.nom_input.text().strip(),
            'matricule': self.matricule_input.text().strip(),
            'bloc': self.bloc_combo.currentText().strip(),
            'gov': self.gov_input.text().strip(),
            'circonscription_electorale': self.circonscription_input.text().strip(),
            'qualite': self.qualite_combo.currentText().strip(),
        }
        
        # Handle commission ID
        commission_text = self.commission_input.text().strip()
        if commission_text:
            try:
                data['fk_commission'] = int(commission_text)
            except ValueError:
                data['fk_commission'] = None
        else:
            data['fk_commission'] = None
        
        # Validate required fields
        if not data['nom_depute']:
            from PyQt5.QtWidgets import QMessageBox
            QMessageBox.warning(self, "Attention", "Le nom du député est obligatoire.")
            return {}
        
        return data
    
    def clear_form(self):
        """Clear form fields"""
        self.id_input.clear()
        self.nom_input.clear()
        self.matricule_input.clear()
        self.bloc_combo.setCurrentIndex(0)
        self.gov_input.clear()
        self.circonscription_input.clear()
        self.qualite_combo.setCurrentIndex(0)
        self.commission_input.clear()
    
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
    window = DeputeWindow()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()