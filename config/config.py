# Configuration file for the application
import os
from typing import Dict, Any

class Config:
    """Application configuration class"""
    
    # Type de base de données : 'postgresql' ou 'sqlite'
    DATABASE_TYPE = os.getenv('DB_TYPE', 'sqlite')  # Changez en 'sqlite' pour SQLite
    
    # Configuration PostgreSQL (Docker ou local)
    POSTGRESQL_CONFIG = {
        'database': os.getenv('DB_NAME', 'chambre_des_deputes'),
        'host': os.getenv('DB_HOST', 'localhost'),
        'user': os.getenv('DB_USER', 'admin_chambre'),
        'password': os.getenv('DB_PASSWORD', 'chambre_secure_2024'),
        'port': os.getenv('DB_PORT', '5432')
    }
    
    # Configuration SQLite (fichier local)
    SQLITE_CONFIG = {
        'database': os.getenv('SQLITE_DB', 'chambre_des_deputes.db')
    }
    
    # Configuration active (basée sur DATABASE_TYPE)
    DATABASE_CONFIG = POSTGRESQL_CONFIG if DATABASE_TYPE == 'postgresql' else SQLITE_CONFIG
    
    # Application settings
    APP_TITLE = "Système de Gestion - Chambre des Députés"
    APP_VERSION = "2.0.0"
    
    # UI Settings
    WINDOW_SIZE = (1400, 800)
    FONT_FAMILY = "Segoe UI"
    FONT_SIZE = 10
    
    # Table settings
    TABLE_ROW_HEIGHT = 35
    TABLE_HEADER_HEIGHT = 40
    
    # Colors (Modern theme)
    COLORS = {
        'primary': '#2E86AB',      # Blue
        'secondary': '#A23B72',    # Purple
        'success': '#F18F01',      # Orange
        'danger': '#C73E1D',       # Red
        'warning': '#F4A261',      # Yellow
        'info': '#264653',         # Dark green
        'light': '#F8F9FA',        # Light gray
        'dark': '#212529',         # Dark gray
        'background': '#FFFFFF',   # White
        'text': '#333333'          # Dark text
    }
    
    # Styles
    BUTTON_STYLE = """
        QPushButton {
            background-color: %s;
            color: white;
            border: none;
            padding: 8px 16px;
            border-radius: 4px;
            font-weight: bold;
            font-size: 10pt;
        }
        QPushButton:hover {
            background-color: %s;
        }
        QPushButton:pressed {
            background-color: %s;
        }
    """
    
    TABLE_STYLE = """
        QTableWidget {
            gridline-color: #E0E0E0;
            background-color: white;
            alternate-background-color: #F8F9FA;
            selection-background-color: #2E86AB;
            font-size: 9pt;
        }
        QTableWidget::item {
            padding: 8px;
            border-bottom: 1px solid #E0E0E0;
        }
        QHeaderView::section {
            background-color: #F1F3F4;
            padding: 8px;
            border: none;
            font-weight: bold;
            color: #333333;
        }
    """
    
    INPUT_STYLE = """
        QLineEdit, QTextEdit, QComboBox, QSpinBox, QDateEdit {
            padding: 8px;
            border: 2px solid #E0E0E0;
            border-radius: 4px;
            font-size: 10pt;
            background-color: white;
        }
        QLineEdit:focus, QTextEdit:focus, QComboBox:focus, QSpinBox:focus, QDateEdit:focus {
            border-color: #2E86AB;
        }
    """
    
    SIDEBAR_STYLE = """
        QWidget#sidebar {
            background-color: #264653;
            color: white;
        }
        QPushButton#nav_button {
            background-color: transparent;
            color: white;
            text-align: left;
            padding: 12px 20px;
            border: none;
            font-size: 11pt;
        }
        QPushButton#nav_button:hover {
            background-color: #2E86AB;
        }
        QPushButton#nav_button:checked {
            background-color: #2E86AB;
            font-weight: bold;
        }
    """

    @classmethod
    def get_button_style(cls, color_type: str = 'primary') -> str:
        """Get button style for specific color type"""
        color = cls.COLORS.get(color_type, cls.COLORS['primary'])
        hover_color = cls._darken_color(color)
        pressed_color = cls._darken_color(hover_color)
        return cls.BUTTON_STYLE % (color, hover_color, pressed_color)
    
    @staticmethod
    def _darken_color(hex_color: str, factor: float = 0.8) -> str:
        """Darken a hex color by a factor"""
        hex_color = hex_color.lstrip('#')
        rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        darkened = tuple(int(c * factor) for c in rgb)
        return '#%02x%02x%02x' % darkened