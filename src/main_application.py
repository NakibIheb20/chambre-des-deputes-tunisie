"""
Main application with navigation and module management
"""
import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QHBoxLayout, 
                             QVBoxLayout, QStackedWidget, QPushButton, QLabel,
                             QFrame, QScrollArea, QSplashScreen, QProgressBar,
                             QStatusBar, QMenuBar, QAction, QMessageBox)
from PyQt5.QtCore import Qt, QTimer, pyqtSignal, QThread
from PyQt5.QtGui import QFont, QPixmap, QPainter, QIcon
from config.config import Config
from src.database.database_manager import DatabaseManager
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class DatabaseTestWorker(QThread):
    """Worker thread for testing database connection"""
    connection_tested = pyqtSignal(bool, str)
    
    def run(self):
        try:
            db = DatabaseManager()
            if db.test_connection():
                self.connection_tested.emit(True, "Connexion à la base de données réussie")
            else:
                self.connection_tested.emit(False, "Échec de la connexion à la base de données")
        except Exception as e:
            self.connection_tested.emit(False, f"Erreur de connexion: {str(e)}")

class SplashScreen(QSplashScreen):
    """Custom splash screen for application startup"""
    
    def __init__(self):
        # Create a simple pixmap for splash screen
        pixmap = QPixmap(600, 400)
        pixmap.fill(Qt.white)
        
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Draw background
        painter.fillRect(pixmap.rect(), Qt.white)
        
        # Draw title
        font = QFont(Config.FONT_FAMILY, 24, QFont.Bold)
        painter.setFont(font)
        painter.setPen(Qt.black)
        painter.drawText(pixmap.rect(), Qt.AlignCenter, Config.APP_TITLE)
        
        # Draw version
        font = QFont(Config.FONT_FAMILY, 12)
        painter.setFont(font)
        painter.drawText(50, 350, f"Version {Config.APP_VERSION}")
        
        painter.end()
        
        super().__init__(pixmap)
        self.setWindowFlags(Qt.WindowStaysOnTopHint | Qt.FramelessWindowHint)
        
        # Progress bar
        self.progress = QProgressBar(self)
        self.progress.setGeometry(50, 320, 500, 20)
        self.progress.setStyleSheet("""
            QProgressBar {
                border: 2px solid grey;
                border-radius: 5px;
                text-align: center;
            }
            QProgressBar::chunk {
                background-color: #2E86AB;
                width: 20px;
            }
        """)
    
    def show_message(self, message: str, progress: int = 0):
        """Show message and update progress"""
        self.showMessage(message, Qt.AlignBottom | Qt.AlignCenter, Qt.black)
        self.progress.setValue(progress)
        QApplication.processEvents()

class NavigationButton(QPushButton):
    """Custom navigation button"""
    
    def __init__(self, text: str, icon: str = "", parent=None):
        super().__init__(parent)
        self.setText(f"{icon} {text}" if icon else text)
        self.setObjectName("nav_button")
        self.setCheckable(True)
        self.setMinimumHeight(50)
        self.setStyleSheet("""
            QPushButton#nav_button {
                background-color: transparent;
                color: white;
                text-align: left;
                padding: 15px 20px;
                border: none;
                font-size: 12pt;
                font-weight: normal;
            }
            QPushButton#nav_button:hover {
                background-color: rgba(46, 134, 171, 0.3);
            }
            QPushButton#nav_button:checked {
                background-color: #2E86AB;
                font-weight: bold;
                border-left: 4px solid #F18F01;
            }
        """)

class Sidebar(QWidget):
    """Navigation sidebar"""
    module_requested = pyqtSignal(str)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("sidebar")
        self.setup_ui()
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Logo/Title area
        title_frame = QFrame()
        title_frame.setStyleSheet(f"background-color: {Config.COLORS['primary']};")
        title_frame.setMinimumHeight(80)
        
        title_layout = QVBoxLayout(title_frame)
        title_label = QLabel("Chambre des\nDéputés")
        title_label.setStyleSheet("""
            color: white;
            font-size: 16pt;
            font-weight: bold;
            text-align: center;
        """)
        title_label.setAlignment(Qt.AlignCenter)
        title_layout.addWidget(title_label)
        
        layout.addWidget(title_frame)
        
        # Navigation buttons
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll_area.setStyleSheet("QScrollArea { border: none; }")
        
        nav_widget = QWidget()
        nav_layout = QVBoxLayout(nav_widget)
        nav_layout.setContentsMargins(0, 0, 0, 0)
        nav_layout.setSpacing(0)
        
        # Navigation items
        nav_items = [
            ("dashboard", "🏠", "Tableau de bord"),
            ("deputes", "👥", "Députés"),
            ("fonctionnaires", "👔", "Fonctionnaires"),
            ("commissions", "🏛️", "Commissions"),
            ("activites", "📅", "Activités"),
            ("audiences", "🎤", "Audiences"),
            ("propositions", "📋", "Propositions"),
            ("visites", "🚶", "Visites"),
        ]
        
        self.nav_buttons = {}
        for module_id, icon, title in nav_items:
            button = NavigationButton(title, icon)
            button.clicked.connect(lambda checked, mid=module_id: self.on_nav_clicked(mid))
            nav_layout.addWidget(button)
            self.nav_buttons[module_id] = button
        
        nav_layout.addStretch()
        
        # Settings and about buttons
        settings_button = NavigationButton("Paramètres", "⚙️")
        about_button = NavigationButton("À propos", "ℹ️")
        
        nav_layout.addWidget(settings_button)
        nav_layout.addWidget(about_button)
        
        scroll_area.setWidget(nav_widget)
        layout.addWidget(scroll_area)
        
        # Set sidebar styling
        self.setStyleSheet(Config.SIDEBAR_STYLE)
        self.setMinimumWidth(250)
        self.setMaximumWidth(250)
    
    def on_nav_clicked(self, module_id: str):
        """Handle navigation button click"""
        # Uncheck all other buttons
        for btn_id, button in self.nav_buttons.items():
            button.setChecked(btn_id == module_id)
        
        self.module_requested.emit(module_id)

class DashboardWidget(QWidget):
    """Dashboard widget showing overview"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # Welcome message
        welcome_label = QLabel("Bienvenue dans le Système de Gestion")
        welcome_label.setStyleSheet(f"""
            QLabel {{
                font-size: 24pt;
                font-weight: bold;
                color: {Config.COLORS['primary']};
                padding: 20px;
                text-align: center;
            }}
        """)
        welcome_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(welcome_label)
        
        # Statistics cards
        stats_layout = QHBoxLayout()
        
        # Create sample statistics cards
        cards_data = [
            ("Députés", "👥", "217", Config.COLORS['primary']),
            ("Commissions", "🏛️", "13", Config.COLORS['secondary']),
            ("Fonctionnaires", "👔", "150", Config.COLORS['success']),
            ("Activités", "📅", "45", Config.COLORS['info']),
        ]
        
        for title, icon, count, color in cards_data:
            card = self.create_stat_card(title, icon, count, color)
            stats_layout.addWidget(card)
        
        layout.addLayout(stats_layout)
        layout.addStretch()
    
    def create_stat_card(self, title: str, icon: str, count: str, color: str) -> QWidget:
        """Create a statistics card"""
        card = QFrame()
        card.setFrameStyle(QFrame.StyledPanel)
        card.setStyleSheet(f"""
            QFrame {{
                background-color: white;
                border: 2px solid {color};
                border-radius: 10px;
                padding: 20px;
            }}
        """)
        
        layout = QVBoxLayout(card)
        
        # Icon and count
        icon_label = QLabel(icon)
        icon_label.setStyleSheet("font-size: 48pt;")
        icon_label.setAlignment(Qt.AlignCenter)
        
        count_label = QLabel(count)
        count_label.setStyleSheet(f"""
            font-size: 36pt;
            font-weight: bold;
            color: {color};
        """)
        count_label.setAlignment(Qt.AlignCenter)
        
        title_label = QLabel(title)
        title_label.setStyleSheet(f"""
            font-size: 14pt;
            color: {color};
            font-weight: bold;
        """)
        title_label.setAlignment(Qt.AlignCenter)
        
        layout.addWidget(icon_label)
        layout.addWidget(count_label)
        layout.addWidget(title_label)
        
        return card

class MainApplication(QMainWindow):
    """Main application window"""
    
    def __init__(self):
        super().__init__()
        self.db_manager = None
        self.current_module = None
        self.setup_ui()
        self.setup_connections()
        self.test_database_connection()
    
    def setup_ui(self):
        """Setup the main UI"""
        self.setWindowTitle(Config.APP_TITLE)
        self.setGeometry(100, 100, *Config.WINDOW_SIZE)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Sidebar
        self.sidebar = Sidebar()
        main_layout.addWidget(self.sidebar)
        
        # Content area
        self.content_stack = QStackedWidget()
        main_layout.addWidget(self.content_stack)
        
        # Add dashboard as default
        dashboard = DashboardWidget()
        self.content_stack.addWidget(dashboard)
        
        # Status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Prêt")
        
        # Menu bar
        self.setup_menu_bar()
    
    def setup_menu_bar(self):
        """Setup menu bar"""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu('Fichier')
        
        exit_action = QAction('Quitter', self)
        exit_action.setShortcut('Ctrl+Q')
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Help menu
        help_menu = menubar.addMenu('Aide')
        
        about_action = QAction('À propos', self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
    
    def setup_connections(self):
        """Setup signal connections"""
        self.sidebar.module_requested.connect(self.load_module)
    
    def test_database_connection(self):
        """Test database connection on startup"""
        self.db_worker = DatabaseTestWorker()
        self.db_worker.connection_tested.connect(self.on_connection_tested)
        self.db_worker.start()
    
    def on_connection_tested(self, success: bool, message: str):
        """Handle database connection test result"""
        if success:
            self.status_bar.showMessage(message, 5000)
            logger.info(message)
        else:
            self.status_bar.showMessage(f"Erreur: {message}")
            logger.error(message)
            QMessageBox.warning(self, "Erreur de connexion", message)
    
    def load_module(self, module_id: str):
        """Load requested module"""
        try:
            if module_id == "dashboard":
                # Dashboard is already loaded at index 0
                self.content_stack.setCurrentIndex(0)
                self.current_module = "dashboard"
                return
            
            # Import and create module widget
            widget = None
            
            if module_id == "deputes":
                from src.modules.depute_module import DeputeWindow
                widget = DeputeWindow()
            elif module_id == "fonctionnaires":
                from src.modules.fonctionnaire_module import FonctionnaireWindow
                widget = FonctionnaireWindow()
            elif module_id == "commissions":
                from src.modules.commission_module import CommissionWindow
                widget = CommissionWindow()
            elif module_id == "activites":
                from src.modules.activite_module import ActiviteWindow
                widget = ActiviteWindow()
            elif module_id == "audiences":
                widget = self.create_placeholder_widget("Audiences", "🎤")
            elif module_id == "propositions":
                widget = self.create_placeholder_widget("Propositions", "📋")
            elif module_id == "visites":
                widget = self.create_placeholder_widget("Visites", "🚶")
            
            if widget:
                # Remove previous module if exists
                if self.current_module and self.current_module != "dashboard":
                    # Remove all widgets except dashboard (index 0)
                    while self.content_stack.count() > 1:
                        widget_to_remove = self.content_stack.widget(1)
                        self.content_stack.removeWidget(widget_to_remove)
                        widget_to_remove.deleteLater()
                
                # Add new widget
                self.content_stack.addWidget(widget)
                self.content_stack.setCurrentWidget(widget)
                self.current_module = module_id
                
                self.status_bar.showMessage(f"Module {module_id} chargé", 3000)
                logger.info(f"Module {module_id} loaded successfully")
        
        except Exception as e:
            error_msg = f"Erreur lors du chargement du module {module_id}: {str(e)}"
            self.status_bar.showMessage(error_msg)
            logger.error(error_msg)
            QMessageBox.critical(self, "Erreur", error_msg)
    
    def create_placeholder_widget(self, title: str, icon: str) -> QWidget:
        """Create placeholder widget for modules not yet implemented"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        label = QLabel(f"{icon}\n{title}\n\nModule en cours de développement")
        label.setStyleSheet(f"""
            QLabel {{
                font-size: 24pt;
                color: {Config.COLORS['primary']};
                text-align: center;
            }}
        """)
        label.setAlignment(Qt.AlignCenter)
        
        layout.addWidget(label)
        return widget
    
    def show_about(self):
        """Show about dialog"""
        QMessageBox.about(
            self, 
            "À propos", 
            f"{Config.APP_TITLE}\n"
            f"Version {Config.APP_VERSION}\n\n"
            "Système de gestion pour la Chambre des Députés\n"
            "Développé avec PyQt5 et PostgreSQL"
        )
    
    def closeEvent(self, event):
        """Handle application close"""
        reply = QMessageBox.question(
            self, 
            'Confirmation', 
            'Êtes-vous sûr de vouloir quitter l\'application?',
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            # Clean up database connections
            if self.db_manager:
                self.db_manager.close_all_connections()
            
            # Stop any running threads
            if hasattr(self, 'db_worker') and self.db_worker.isRunning():
                self.db_worker.quit()
                self.db_worker.wait()
            
            event.accept()
        else:
            event.ignore()

def main():
    """Main application entry point"""
    app = QApplication(sys.argv)
    
    # Set application properties
    app.setApplicationName(Config.APP_TITLE)
    app.setApplicationVersion(Config.APP_VERSION)
    app.setOrganizationName("Chambre des Députés")
    
    # Set global font
    font = QFont(Config.FONT_FAMILY, Config.FONT_SIZE)
    app.setFont(font)
    
    # Show splash screen
    splash = SplashScreen()
    splash.show()
    
    # Initialize application components
    splash.show_message("Initialisation de l'application...", 20)
    QTimer.singleShot(500, lambda: splash.show_message("Connexion à la base de données...", 40))
    QTimer.singleShot(1000, lambda: splash.show_message("Chargement des modules...", 60))
    QTimer.singleShot(1500, lambda: splash.show_message("Finalisation...", 80))
    
    # Create main window
    def show_main_window():
        splash.show_message("Prêt!", 100)
        main_window = MainApplication()
        main_window.show()
        splash.finish(main_window)
    
    QTimer.singleShot(2000, show_main_window)
    
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()