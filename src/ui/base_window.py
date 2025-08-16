"""
Base window class for common functionality across all modules
"""
from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QTableWidget, QTableWidgetItem, QPushButton, 
                             QLineEdit, QLabel, QMessageBox, QHeaderView,
                             QFrame, QSplitter, QFormLayout, QGroupBox,
                             QProgressBar, QStatusBar, QComboBox, QSpinBox,
                             QDateEdit, QTextEdit)
from PyQt5.QtCore import Qt, QThread, pyqtSignal, QTimer
from PyQt5.QtGui import QFont, QIcon, QPalette, QColor
from typing import List, Dict, Any, Optional
import logging
from config.config import Config
from src.database.database_manager import BaseRepository

logger = logging.getLogger(__name__)

class DatabaseWorker(QThread):
    """Worker thread for database operations"""
    data_loaded = pyqtSignal(list)
    error_occurred = pyqtSignal(str)
    operation_completed = pyqtSignal(str)
    
    def __init__(self, repository: BaseRepository, operation: str, **kwargs):
        super().__init__()
        self.repository = repository
        self.operation = operation
        self.kwargs = kwargs
    
    def run(self):
        try:
            if self.operation == 'get_all':
                data = self.repository.get_all()
                self.data_loaded.emit(data)
            elif self.operation == 'insert':
                self.repository.insert(self.kwargs['data'])
                self.operation_completed.emit("Données ajoutées avec succès")
            elif self.operation == 'update':
                self.repository.update(self.kwargs['id'], self.kwargs['data'])
                self.operation_completed.emit("Données mises à jour avec succès")
            elif self.operation == 'delete':
                self.repository.delete(self.kwargs['id'])
                self.operation_completed.emit("Données supprimées avec succès")
            elif self.operation == 'search':
                data = self.repository.search(self.kwargs['term'], self.kwargs['columns'])
                self.data_loaded.emit(data)
        except Exception as e:
            self.error_occurred.emit(str(e))

class ModernTableWidget(QTableWidget):
    """Enhanced table widget with modern styling"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_table()
    
    def setup_table(self):
        """Setup table appearance and behavior"""
        # Apply modern styling
        self.setStyleSheet(Config.TABLE_STYLE)
        
        # Set table properties
        self.setAlternatingRowColors(True)
        self.setSelectionBehavior(QTableWidget.SelectRows)
        self.setSelectionMode(QTableWidget.SingleSelection)
        self.setSortingEnabled(True)
        
        # Header properties
        header = self.horizontalHeader()
        header.setDefaultSectionSize(150)
        header.setStretchLastSection(True)
        header.setSectionResizeMode(QHeaderView.Interactive)
        
        # Vertical header
        v_header = self.verticalHeader()
        v_header.setDefaultSectionSize(Config.TABLE_ROW_HEIGHT)
        v_header.setVisible(False)
    
    def load_data(self, data: List[Dict[str, Any]], columns: List[str] = None):
        """Load data into table"""
        if not data:
            self.setRowCount(0)
            return
        
        # Set up columns
        if columns is None:
            columns = list(data[0].keys())
        
        self.setColumnCount(len(columns))
        self.setHorizontalHeaderLabels(columns)
        
        # Load data
        self.setRowCount(len(data))
        for row_idx, row_data in enumerate(data):
            for col_idx, column in enumerate(columns):
                value = row_data.get(column, '')
                item = QTableWidgetItem(str(value) if value is not None else '')
                self.setItem(row_idx, col_idx, item)
        
        # Resize columns to content
        self.resizeColumnsToContents()

class ModernButton(QPushButton):
    """Enhanced button with modern styling"""
    
    def __init__(self, text: str, button_type: str = 'primary', parent=None):
        super().__init__(text, parent)
        self.setStyleSheet(Config.get_button_style(button_type))
        self.setMinimumHeight(35)
        self.setCursor(Qt.PointingHandCursor)

class SearchWidget(QWidget):
    """Reusable search widget"""
    search_requested = pyqtSignal(str)
    
    def __init__(self, placeholder: str = "Rechercher...", parent=None):
        super().__init__(parent)
        self.setup_ui(placeholder)
    
    def setup_ui(self, placeholder: str):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(placeholder)
        self.search_input.setStyleSheet(Config.INPUT_STYLE)
        self.search_input.returnPressed.connect(self.perform_search)
        
        self.search_button = ModernButton("🔍 Rechercher", 'info')
        self.search_button.clicked.connect(self.perform_search)
        
        self.clear_button = ModernButton("✕ Effacer", 'secondary')
        self.clear_button.clicked.connect(self.clear_search)
        
        layout.addWidget(self.search_input)
        layout.addWidget(self.search_button)
        layout.addWidget(self.clear_button)
    
    def perform_search(self):
        search_term = self.search_input.text().strip()
        if search_term:
            self.search_requested.emit(search_term)
    
    def clear_search(self):
        self.search_input.clear()
        self.search_requested.emit("")

class BaseWindow(QMainWindow):
    """Base window class with common functionality"""
    
    def __init__(self, title: str, repository: BaseRepository, columns: List[str], 
                 search_columns: List[str] = None, parent=None):
        super().__init__(parent)
        self.title = title
        self.repository = repository
        self.columns = columns
        self.search_columns = search_columns or columns
        self.current_data = []
        
        self.setup_ui()
        self.setup_connections()
        self.load_data()
    
    def setup_ui(self):
        """Setup the user interface"""
        self.setWindowTitle(self.title)
        self.setGeometry(100, 100, *Config.WINDOW_SIZE)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(10)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # Title
        title_label = QLabel(self.title)
        title_label.setStyleSheet(f"""
            QLabel {{
                font-size: 18pt;
                font-weight: bold;
                color: {Config.COLORS['primary']};
                padding: 10px 0;
            }}
        """)
        main_layout.addWidget(title_label)
        
        # Search widget
        self.search_widget = SearchWidget(f"Rechercher dans {self.title.lower()}...")
        main_layout.addWidget(self.search_widget)
        
        # Splitter for table and form
        splitter = QSplitter(Qt.Horizontal)
        main_layout.addWidget(splitter)
        
        # Left side - Table
        table_frame = QFrame()
        table_layout = QVBoxLayout(table_frame)
        
        # Table controls
        table_controls = QHBoxLayout()
        self.refresh_button = ModernButton("🔄 Actualiser", 'info')
        self.delete_button = ModernButton("🗑️ Supprimer", 'danger')
        
        table_controls.addWidget(self.refresh_button)
        table_controls.addWidget(self.delete_button)
        table_controls.addStretch()
        
        table_layout.addLayout(table_controls)
        
        # Table
        self.table = ModernTableWidget()
        table_layout.addWidget(self.table)
        
        splitter.addWidget(table_frame)
        
        # Right side - Form
        self.form_frame = self.create_form()
        splitter.addWidget(self.form_frame)
        
        # Set splitter proportions
        splitter.setSizes([800, 600])
        
        # Status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        self.status_bar.addPermanentWidget(self.progress_bar)
    
    def create_form(self) -> QWidget:
        """Create form widget - to be overridden by subclasses"""
        form_frame = QFrame()
        form_frame.setFrameStyle(QFrame.StyledPanel)
        form_layout = QVBoxLayout(form_frame)
        
        # Form title
        form_title = QLabel("Formulaire")
        form_title.setStyleSheet(f"""
            QLabel {{
                font-size: 14pt;
                font-weight: bold;
                color: {Config.COLORS['primary']};
                padding: 10px 0;
            }}
        """)
        form_layout.addWidget(form_title)
        
        # Form fields container
        self.form_widget = QWidget()
        self.form_layout = QFormLayout(self.form_widget)
        form_layout.addWidget(self.form_widget)
        
        # Form buttons
        button_layout = QHBoxLayout()
        self.add_button = ModernButton("➕ Ajouter", 'success')
        self.update_button = ModernButton("✏️ Modifier", 'warning')
        self.clear_button = ModernButton("🗑️ Vider", 'secondary')
        
        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.update_button)
        button_layout.addWidget(self.clear_button)
        
        form_layout.addLayout(button_layout)
        form_layout.addStretch()
        
        return form_frame
    
    def setup_connections(self):
        """Setup signal connections"""
        # Table connections
        self.table.itemSelectionChanged.connect(self.on_selection_changed)
        
        # Button connections
        self.refresh_button.clicked.connect(self.load_data)
        self.delete_button.clicked.connect(self.delete_record)
        self.add_button.clicked.connect(self.add_record)
        self.update_button.clicked.connect(self.update_record)
        self.clear_button.clicked.connect(self.clear_form)
        
        # Search connections
        self.search_widget.search_requested.connect(self.search_data)
    
    def load_data(self):
        """Load data from database"""
        self.show_progress("Chargement des données...")
        
        self.worker = DatabaseWorker(self.repository, 'get_all')
        self.worker.data_loaded.connect(self.on_data_loaded)
        self.worker.error_occurred.connect(self.on_error)
        self.worker.start()
    
    def search_data(self, search_term: str):
        """Search data"""
        if not search_term:
            self.load_data()
            return
        
        self.show_progress("Recherche en cours...")
        
        self.worker = DatabaseWorker(
            self.repository, 'search', 
            term=search_term, columns=self.search_columns
        )
        self.worker.data_loaded.connect(self.on_data_loaded)
        self.worker.error_occurred.connect(self.on_error)
        self.worker.start()
    
    def on_data_loaded(self, data: List[Dict[str, Any]]):
        """Handle data loaded from database"""
        self.current_data = data
        self.table.load_data(data, self.columns)
        self.hide_progress()
        self.status_bar.showMessage(f"{len(data)} enregistrement(s) chargé(s)", 3000)
    
    def on_selection_changed(self):
        """Handle table selection change"""
        current_row = self.table.currentRow()
        if current_row >= 0 and current_row < len(self.current_data):
            record = self.current_data[current_row]
            self.populate_form(record)
    
    def populate_form(self, record: Dict[str, Any]):
        """Populate form with record data - to be overridden"""
        pass
    
    def get_form_data(self) -> Dict[str, Any]:
        """Get data from form - to be overridden"""
        return {}
    
    def clear_form(self):
        """Clear form fields - to be overridden"""
        pass
    
    def add_record(self):
        """Add new record"""
        data = self.get_form_data()
        if not data:
            return
        
        self.show_progress("Ajout en cours...")
        
        self.worker = DatabaseWorker(self.repository, 'insert', data=data)
        self.worker.operation_completed.connect(self.on_operation_completed)
        self.worker.error_occurred.connect(self.on_error)
        self.worker.start()
    
    def update_record(self):
        """Update selected record"""
        current_row = self.table.currentRow()
        if current_row < 0:
            QMessageBox.warning(self, "Attention", "Veuillez sélectionner un enregistrement à modifier.")
            return
        
        record = self.current_data[current_row]
        record_id = record[self.repository.id_column]
        data = self.get_form_data()
        
        if not data:
            return
        
        self.show_progress("Mise à jour en cours...")
        
        self.worker = DatabaseWorker(self.repository, 'update', id=record_id, data=data)
        self.worker.operation_completed.connect(self.on_operation_completed)
        self.worker.error_occurred.connect(self.on_error)
        self.worker.start()
    
    def delete_record(self):
        """Delete selected record"""
        current_row = self.table.currentRow()
        if current_row < 0:
            QMessageBox.warning(self, "Attention", "Veuillez sélectionner un enregistrement à supprimer.")
            return
        
        record = self.current_data[current_row]
        record_id = record[self.repository.id_column]
        
        reply = QMessageBox.question(
            self, "Confirmation", 
            "Êtes-vous sûr de vouloir supprimer cet enregistrement ?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            self.show_progress("Suppression en cours...")
            
            self.worker = DatabaseWorker(self.repository, 'delete', id=record_id)
            self.worker.operation_completed.connect(self.on_operation_completed)
            self.worker.error_occurred.connect(self.on_error)
            self.worker.start()
    
    def on_operation_completed(self, message: str):
        """Handle operation completion"""
        self.hide_progress()
        self.status_bar.showMessage(message, 3000)
        self.clear_form()
        self.load_data()  # Refresh data
    
    def on_error(self, error_message: str):
        """Handle errors"""
        self.hide_progress()
        QMessageBox.critical(self, "Erreur", f"Une erreur s'est produite :\n{error_message}")
        logger.error(f"Database error: {error_message}")
    
    def show_progress(self, message: str):
        """Show progress indicator"""
        self.progress_bar.setVisible(True)
        self.status_bar.showMessage(message)
    
    def hide_progress(self):
        """Hide progress indicator"""
        self.progress_bar.setVisible(False)
    
    def closeEvent(self, event):
        """Handle window close event"""
        if hasattr(self, 'worker') and self.worker.isRunning():
            self.worker.quit()
            self.worker.wait()
        event.accept()