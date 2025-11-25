"""
Design System Amélioré v2.0 pour l'interface PyQt6
Avec support: Dark Mode, Animations, Composants Avancés, Themes

Améliorations:
- Type hints complets
- Dark mode support
- Animations prédéfinies
- Composants avancés (Card, Badge, Alert, Toast)
- Responsive breakpoints
- Theme manager
- Cache stylesheets
"""
from typing import Optional, Dict, Callable, Any
from enum import Enum
from functools import lru_cache
from PyQt6.QtGui import QColor, QFont, QPalette
from PyQt6.QtWidgets import (
    QPushButton, QWidget, QLabel, QVBoxLayout,
    QHBoxLayout, QFrame, QGraphicsOpacityEffect
)
from PyQt6.QtCore import (
    Qt, QPropertyAnimation, QEasingCurve, 
    QParallelAnimationGroup, QTimer, pyqtSignal
)
from config import COLORS


class Theme(Enum):
    """Thèmes disponibles"""
    LIGHT = "light"
    DARK = "dark"
    CUSTOM = "custom"


class AnimationType(Enum):
    """Types d'animations"""
    FADE_IN = "fade_in"
    FADE_OUT = "fade_out"
    SLIDE_LEFT = "slide_left"
    SLIDE_RIGHT = "slide_right"
    SLIDE_UP = "slide_up"
    SLIDE_DOWN = "slide_down"
    PULSE = "pulse"
    SHAKE = "shake"


class ComponentSize(Enum):
    """Tailles de composants"""
    SMALL = "small"
    MEDIUM = "medium"
    LARGE = "large"
    EXTRA_LARGE = "extra_large"


class DesignSystemV2:
    """Système de design centralisé avec fonctionnalités avancées"""
    
    # Current theme
    _current_theme: Theme = Theme.LIGHT
    
    # ============================================================================
    # COLORS - Light Theme
    # ============================================================================
    PRIMARY = QColor(COLORS['primary'])
    SUCCESS = QColor(COLORS['success'])
    ERROR = QColor(COLORS['error'])
    WARNING = QColor(COLORS['warning'])
    BACKGROUND = QColor(COLORS['background'])
    TEXT = QColor(COLORS['text'])
    SURFACE = QColor(COLORS['surface'])
    BORDER = QColor(COLORS['border'])
    
    # Extended colors
    INFO = QColor('#0078D4')  # Bleu informatif
    SECONDARY = QColor('#605E5C')  # Gris secondaire
    MUTED = QColor('#8A8886')  # Gris muet
    
    # ============================================================================
    # COLORS - Dark Theme
    # ============================================================================
    DARK_COLORS: Dict[str, QColor] = {
        'primary': QColor('#1E90FF'),  # Bleu plus clair pour dark
        'success': QColor('#4CAF50'),
        'error': QColor('#F44336'),
        'warning': QColor('#FFC107'),
        'background': QColor('#1E1E1E'),
        'text': QColor('#E0E0E0'),
        'surface': QColor('#2D2D2D'),
        'border': QColor('#3D3D3D'),
        'info': QColor('#29B6F6'),
        'secondary': QColor('#757575'),
        'muted': QColor('#9E9E9E'),
    }
    
    # ============================================================================
    # FONTS
    # ============================================================================
    FONT_FAMILY = "Segoe UI"
    FONT_FALLBACK = "Arial, sans-serif"
    
    FONT_HEADING1 = QFont(FONT_FAMILY, 18, QFont.Weight.Bold)
    FONT_HEADING2 = QFont(FONT_FAMILY, 14, QFont.Weight.Bold)
    FONT_HEADING3 = QFont(FONT_FAMILY, 12, QFont.Weight.Bold)
    FONT_BODY = QFont(FONT_FAMILY, 10)
    FONT_LABEL = QFont(FONT_FAMILY, 9)
    FONT_BUTTON = QFont(FONT_FAMILY, 10, QFont.Weight.Bold)
    FONT_CAPTION = QFont(FONT_FAMILY, 8)
    
    # ============================================================================
    # SPACING
    # ============================================================================
    SPACING_BASE = 4
    SPACING_XS = SPACING_BASE  # 4px
    SPACING_SM = SPACING_BASE * 2  # 8px
    SPACING_MD = SPACING_BASE * 4  # 16px
    SPACING_LG = SPACING_BASE * 6  # 24px
    SPACING_XL = SPACING_BASE * 8  # 32px
    
    PADDING_STANDARD = 16
    MARGIN_STANDARD = 20
    CONTROL_GAP = 8
    
    # ============================================================================
    # RESPONSIVE BREAKPOINTS
    # ============================================================================
    BREAKPOINTS: Dict[str, int] = {
        'mobile': 480,
        'tablet': 768,
        'desktop': 1024,
        'wide': 1440,
        '4k': 2560,
    }
    
    # ============================================================================
    # ANIMATIONS
    # ============================================================================
    ANIMATION_DURATION_FAST = 150  # ms
    ANIMATION_DURATION_NORMAL = 300  # ms
    ANIMATION_DURATION_SLOW = 500  # ms
    
    # ============================================================================
    # COMPONENT SIZES
    # ============================================================================
    COMPONENT_HEIGHTS: Dict[str, int] = {
        'small': 28,
        'medium': 36,
        'large': 44,
        'extra_large': 52,
    }
    
    # ============================================================================
    # THEME MANAGEMENT
    # ============================================================================
    
    @classmethod
    def set_theme(cls, theme: Theme) -> None:
        """Changer le thème actif"""
        cls._current_theme = theme
        
        # Mettre à jour les couleurs selon le thème
        if theme == Theme.DARK:
            cls.PRIMARY = cls.DARK_COLORS['primary']
            cls.SUCCESS = cls.DARK_COLORS['success']
            cls.ERROR = cls.DARK_COLORS['error']
            cls.WARNING = cls.DARK_COLORS['warning']
            cls.BACKGROUND = cls.DARK_COLORS['background']
            cls.TEXT = cls.DARK_COLORS['text']
            cls.SURFACE = cls.DARK_COLORS['surface']
            cls.BORDER = cls.DARK_COLORS['border']
            cls.INFO = cls.DARK_COLORS['info']
            cls.SECONDARY = cls.DARK_COLORS['secondary']
            cls.MUTED = cls.DARK_COLORS['muted']
        else:  # Light theme
            cls.PRIMARY = QColor(COLORS['primary'])
            cls.SUCCESS = QColor(COLORS['success'])
            cls.ERROR = QColor(COLORS['error'])
            cls.WARNING = QColor(COLORS['warning'])
            cls.BACKGROUND = QColor(COLORS['background'])
            cls.TEXT = QColor(COLORS['text'])
            cls.SURFACE = QColor(COLORS['surface'])
            cls.BORDER = QColor(COLORS['border'])
            cls.INFO = QColor('#0078D4')
            cls.SECONDARY = QColor('#605E5C')
            cls.MUTED = QColor('#8A8886')
        
        # Clear cache pour regénérer les stylesheets
        cls.get_button_stylesheet.cache_clear()
        cls.get_input_stylesheet.cache_clear()
        cls.get_table_stylesheet.cache_clear()
        cls.get_panel_stylesheet.cache_clear()
    
    @classmethod
    def get_current_theme(cls) -> Theme:
        """Obtenir le thème actuel"""
        return cls._current_theme
    
    @classmethod
    def toggle_theme(cls) -> Theme:
        """Basculer entre light et dark"""
        new_theme = Theme.DARK if cls._current_theme == Theme.LIGHT else Theme.LIGHT
        cls.set_theme(new_theme)
        return new_theme
    
    # ============================================================================
    # STYLESHEETS - Cached for Performance
    # ============================================================================
    
    @staticmethod
    @lru_cache(maxsize=32)
    def get_button_stylesheet(color: str, hover_color: Optional[str] = None) -> str:
        """
        Générer stylesheet pour bouton (cached)
        
        Args:
            color: Couleur hex du bouton
            hover_color: Couleur hover (auto si None)
        
        Returns:
            str: Stylesheet complet
        """
        color_obj = QColor(color)
        if hover_color is None:
            hover_color_obj = color_obj.darker(110)
        else:
            hover_color_obj = QColor(hover_color)
        
        pressed_color = color_obj.darker(120)
        
        return f"""
            QPushButton {{
                background-color: {color_obj.name()};
                color: white;
                border: none;
                border-radius: 6px;
                padding: 10px 20px;
                font-weight: bold;
                font-size: 10pt;
                min-height: 36px;
            }}
            QPushButton:hover {{
                background-color: {hover_color_obj.name()};
            }}
            QPushButton:pressed {{
                background-color: {pressed_color.name()};
            }}
            QPushButton:disabled {{
                background-color: #CCCCCC;
                color: #666666;
            }}
            QPushButton:focus {{
                outline: 2px solid {color_obj.name()};
                outline-offset: 2px;
            }}
        """
    
    @staticmethod
    @lru_cache(maxsize=8)
    def get_input_stylesheet() -> str:
        """Stylesheet pour champs de saisie (cached)"""
        is_dark = DesignSystemV2._current_theme == Theme.DARK
        
        bg_color = '#2D2D2D' if is_dark else 'white'
        border_color = '#3D3D3D' if is_dark else '#E0E0E0'
        text_color = '#E0E0E0' if is_dark else '#333333'
        disabled_bg = '#1E1E1E' if is_dark else '#F5F5F5'
        disabled_text = '#666666' if is_dark else '#999999'
        focus_color = '#1E90FF' if is_dark else '#0078D4'
        
        return f"""
            QLineEdit, QTextEdit, QComboBox, QSpinBox, QDoubleSpinBox {{
                border: 1px solid {border_color};
                border-radius: 4px;
                padding: 6px 10px;
                background-color: {bg_color};
                color: {text_color};
                font-size: 10pt;
                min-height: 28px;
            }}
            QLineEdit:focus, QTextEdit:focus, QComboBox:focus {{
                border: 2px solid {focus_color};
            }}
            QLineEdit:disabled, QTextEdit:disabled, QComboBox:disabled {{
                background-color: {disabled_bg};
                color: {disabled_text};
            }}
            QLineEdit:hover, QTextEdit:hover, QComboBox:hover {{
                border-color: {focus_color};
            }}
        """
    
    @staticmethod
    @lru_cache(maxsize=8)
    def get_table_stylesheet() -> str:
        """Stylesheet pour tableaux (cached)"""
        is_dark = DesignSystemV2._current_theme == Theme.DARK
        
        bg_color = '#2D2D2D' if is_dark else 'white'
        border_color = '#3D3D3D' if is_dark else '#E0E0E0'
        text_color = '#E0E0E0' if is_dark else '#333333'
        header_bg = '#1E90FF' if is_dark else '#0078D4'
        selected_bg = '#1E90FF' if is_dark else '#0078D4'
        alternate_bg = '#252525' if is_dark else '#F9F9F9'
        
        return f"""
            QTableWidget {{
                border: 1px solid {border_color};
                border-radius: 4px;
                background-color: {bg_color};
                gridline-color: {border_color};
                color: {text_color};
                font-size: 10pt;
                alternate-background-color: {alternate_bg};
            }}
            QTableWidget::item {{
                padding: 8px;
                border: none;
            }}
            QTableWidget::item:selected {{
                background-color: {selected_bg};
                color: white;
            }}
            QTableWidget::item:hover {{
                background-color: rgba(0, 120, 212, 0.1);
            }}
            QHeaderView::section {{
                background-color: {header_bg};
                color: white;
                padding: 10px;
                border: none;
                font-weight: bold;
                font-size: 10pt;
            }}
            QHeaderView::section:hover {{
                background-color: {QColor(header_bg).darker(110).name()};
            }}
        """
    
    @staticmethod
    @lru_cache(maxsize=8)
    def get_panel_stylesheet() -> str:
        """Stylesheet pour panneaux (cached)"""
        is_dark = DesignSystemV2._current_theme == Theme.DARK
        
        bg_color = '#2D2D2D' if is_dark else 'white'
        border_color = '#3D3D3D' if is_dark else '#E0E0E0'
        title_color = '#1E90FF' if is_dark else '#0078D4'
        
        return f"""
            QGroupBox {{
                border: 1px solid {border_color};
                border-radius: 6px;
                margin-top: 12px;
                padding-top: 16px;
                background-color: {bg_color};
                font-weight: bold;
            }}
            QGroupBox::title {{
                subcontrol-origin: margin;
                subcontrol-position: top left;
                padding: 0 8px;
                color: {title_color};
            }}
        """
    
    # ============================================================================
    # BUTTON STYLES
    # ============================================================================
    
    @classmethod
    def style_primary_button(cls, button: QPushButton, size: ComponentSize = ComponentSize.MEDIUM) -> None:
        """Styliser bouton primaire"""
        button.setStyleSheet(cls.get_button_stylesheet(cls.PRIMARY.name()))
        button.setFont(cls.FONT_BUTTON)
        button.setMinimumHeight(cls.COMPONENT_HEIGHTS[size.value])
    
    @classmethod
    def style_success_button(cls, button: QPushButton, size: ComponentSize = ComponentSize.MEDIUM) -> None:
        """Styliser bouton succès"""
        button.setStyleSheet(cls.get_button_stylesheet(cls.SUCCESS.name()))
        button.setFont(cls.FONT_BUTTON)
        button.setMinimumHeight(cls.COMPONENT_HEIGHTS[size.value])
    
    @classmethod
    def style_error_button(cls, button: QPushButton, size: ComponentSize = ComponentSize.MEDIUM) -> None:
        """Styliser bouton erreur"""
        button.setStyleSheet(cls.get_button_stylesheet(cls.ERROR.name()))
        button.setFont(cls.FONT_BUTTON)
        button.setMinimumHeight(cls.COMPONENT_HEIGHTS[size.value])
    
    @classmethod
    def style_warning_button(cls, button: QPushButton, size: ComponentSize = ComponentSize.MEDIUM) -> None:
        """Styliser bouton avertissement"""
        button.setStyleSheet(cls.get_button_stylesheet(cls.WARNING.name()))
        button.setFont(cls.FONT_BUTTON)
        button.setMinimumHeight(cls.COMPONENT_HEIGHTS[size.value])
    
    @classmethod
    def style_secondary_button(cls, button: QPushButton, size: ComponentSize = ComponentSize.MEDIUM) -> None:
        """Styliser bouton secondaire"""
        button.setStyleSheet(cls.get_button_stylesheet(cls.SECONDARY.name()))
        button.setFont(cls.FONT_BUTTON)
        button.setMinimumHeight(cls.COMPONENT_HEIGHTS[size.value])
    
    # ============================================================================
    # ANIMATIONS
    # ============================================================================
    
    @staticmethod
    def create_fade_animation(
        widget: QWidget, 
        duration: int = 300, 
        start_value: float = 0.0, 
        end_value: float = 1.0
    ) -> QPropertyAnimation:
        """
        Créer animation de fade
        
        Args:
            widget: Widget à animer
            duration: Durée en ms
            start_value: Opacité de départ (0.0-1.0)
            end_value: Opacité finale (0.0-1.0)
        
        Returns:
            QPropertyAnimation: Animation configurée
        """
        effect = QGraphicsOpacityEffect(widget)
        widget.setGraphicsEffect(effect)
        
        animation = QPropertyAnimation(effect, b"opacity")
        animation.setDuration(duration)
        animation.setStartValue(start_value)
        animation.setEndValue(end_value)
        animation.setEasingCurve(QEasingCurve.Type.InOutQuad)
        
        return animation
    
    @staticmethod
    def create_slide_animation(
        widget: QWidget,
        duration: int = 300,
        start_pos: tuple = (0, 0),
        end_pos: tuple = (0, 0)
    ) -> QPropertyAnimation:
        """
        Créer animation de slide
        
        Args:
            widget: Widget à animer
            duration: Durée en ms
            start_pos: Position de départ (x, y)
            end_pos: Position finale (x, y)
        
        Returns:
            QPropertyAnimation: Animation configurée
        """
        animation = QPropertyAnimation(widget, b"pos")
        animation.setDuration(duration)
        animation.setStartValue(start_pos)
        animation.setEndValue(end_pos)
        animation.setEasingCurve(QEasingCurve.Type.OutCubic)
        
        return animation
    
    @staticmethod
    def fade_in(widget: QWidget, duration: int = 300, on_finished: Optional[Callable] = None) -> None:
        """Faire apparaître un widget en fondu"""
        animation = DesignSystemV2.create_fade_animation(widget, duration, 0.0, 1.0)
        if on_finished:
            animation.finished.connect(on_finished)
        animation.start()
    
    @staticmethod
    def fade_out(widget: QWidget, duration: int = 300, on_finished: Optional[Callable] = None) -> None:
        """Faire disparaître un widget en fondu"""
        animation = DesignSystemV2.create_fade_animation(widget, duration, 1.0, 0.0)
        if on_finished:
            animation.finished.connect(on_finished)
        animation.start()
    
    # ============================================================================
    # ADVANCED COMPONENTS
    # ============================================================================
    
    @classmethod
    def create_card(
        cls,
        title: str = "",
        content: str = "",
        parent: Optional[QWidget] = None
    ) -> QFrame:
        """
        Créer un composant Card
        
        Args:
            title: Titre de la carte
            content: Contenu de la carte
            parent: Widget parent
        
        Returns:
            QFrame: Carte configurée
        """
        card = QFrame(parent)
        card.setFrameShape(QFrame.Shape.StyledPanel)
        
        is_dark = cls._current_theme == Theme.DARK
        bg_color = '#2D2D2D' if is_dark else 'white'
        border_color = '#3D3D3D' if is_dark else '#E0E0E0'
        
        card.setStyleSheet(f"""
            QFrame {{
                background-color: {bg_color};
                border: 1px solid {border_color};
                border-radius: 8px;
                padding: {cls.SPACING_MD}px;
            }}
            QFrame:hover {{
                box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
            }}
        """)
        
        layout = QVBoxLayout(card)
        layout.setSpacing(cls.SPACING_SM)
        
        if title:
            title_label = QLabel(title)
            title_label.setFont(cls.FONT_HEADING3)
            layout.addWidget(title_label)
        
        if content:
            content_label = QLabel(content)
            content_label.setFont(cls.FONT_BODY)
            content_label.setWordWrap(True)
            layout.addWidget(content_label)
        
        return card
    
    @classmethod
    def create_badge(
        cls,
        text: str,
        color_type: str = "primary",
        parent: Optional[QWidget] = None
    ) -> QLabel:
        """
        Créer un badge
        
        Args:
            text: Texte du badge
            color_type: Type de couleur (primary, success, error, warning, info)
            parent: Widget parent
        
        Returns:
            QLabel: Badge configuré
        """
        badge = QLabel(text, parent)
        badge.setFont(cls.FONT_CAPTION)
        badge.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Choisir la couleur
        color_map = {
            'primary': cls.PRIMARY,
            'success': cls.SUCCESS,
            'error': cls.ERROR,
            'warning': cls.WARNING,
            'info': cls.INFO,
            'secondary': cls.SECONDARY,
        }
        
        color = color_map.get(color_type, cls.PRIMARY)
        
        badge.setStyleSheet(f"""
            QLabel {{
                background-color: {color.name()};
                color: white;
                border-radius: 10px;
                padding: 2px 8px;
                font-weight: bold;
            }}
        """)
        
        badge.setFixedHeight(20)
        
        return badge
    
    @classmethod
    def create_alert(
        cls,
        message: str,
        alert_type: str = "info",
        closable: bool = True,
        parent: Optional[QWidget] = None
    ) -> QFrame:
        """
        Créer une alerte
        
        Args:
            message: Message de l'alerte
            alert_type: Type (info, success, warning, error)
            closable: Afficher bouton fermer
            parent: Widget parent
        
        Returns:
            QFrame: Alerte configurée
        """
        alert = QFrame(parent)
        alert.setFrameShape(QFrame.Shape.StyledPanel)
        
        # Couleurs selon le type
        colors = {
            'info': (cls.INFO, '#E3F2FD'),
            'success': (cls.SUCCESS, '#E8F5E9'),
            'warning': (cls.WARNING, '#FFF3E0'),
            'error': (cls.ERROR, '#FFEBEE'),
        }
        
        icon_color, bg_color = colors.get(alert_type, colors['info'])
        
        is_dark = cls._current_theme == Theme.DARK
        if is_dark:
            bg_color = icon_color.darker(150).name()
        
        alert.setStyleSheet(f"""
            QFrame {{
                background-color: {bg_color};
                border-left: 4px solid {icon_color.name()};
                border-radius: 4px;
                padding: {cls.SPACING_MD}px;
            }}
        """)
        
        layout = QHBoxLayout(alert)
        
        # Icon
        icon_map = {
            'info': 'ℹ️',
            'success': '✅',
            'warning': '⚠️',
            'error': '❌',
        }
        icon = QLabel(icon_map.get(alert_type, 'ℹ️'))
        icon.setFont(cls.FONT_HEADING2)
        layout.addWidget(icon)
        
        # Message
        msg_label = QLabel(message)
        msg_label.setFont(cls.FONT_BODY)
        msg_label.setWordWrap(True)
        layout.addWidget(msg_label, 1)
        
        # Close button
        if closable:
            close_btn = QPushButton("✕")
            close_btn.setFixedSize(24, 24)
            close_btn.setStyleSheet("""
                QPushButton {
                    border: none;
                    background: transparent;
                    font-size: 14pt;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background: rgba(0, 0, 0, 0.1);
                    border-radius: 12px;
                }
            """)
            close_btn.clicked.connect(alert.hide)
            layout.addWidget(close_btn)
        
        return alert
    
    # ============================================================================
    # GLOBAL STYLESHEET
    # ============================================================================
    
    @classmethod
    def apply_global_stylesheet(cls, app: Any) -> None:
        """Appliquer stylesheet global à l'application"""
        is_dark = cls._current_theme == Theme.DARK
        
        bg_color = '#1E1E1E' if is_dark else COLORS['background']
        text_color = '#E0E0E0' if is_dark else COLORS['text']
        
        stylesheet = f"""
            * {{
                font-family: "{cls.FONT_FAMILY}", {cls.FONT_FALLBACK};
            }}
            
            QMainWindow, QDialog, QWidget {{
                background-color: {bg_color};
                color: {text_color};
            }}
            
            QLabel {{
                color: {text_color};
                font-size: 10pt;
            }}
            
            {cls.get_input_stylesheet()}
            {cls.get_table_stylesheet()}
            {cls.get_panel_stylesheet()}
            
            /* Scrollbars */
            QScrollBar:vertical {{
                border: none;
                background: {'#2D2D2D' if is_dark else '#F0F0F0'};
                width: 12px;
                margin: 0px;
            }}
            
            QScrollBar::handle:vertical {{
                background: {'#505050' if is_dark else '#C0C0C0'};
                min-height: 20px;
                border-radius: 6px;
            }}
            
            QScrollBar::handle:vertical:hover {{
                background: {'#606060' if is_dark else '#A0A0A0'};
            }}
            
            /* Tooltips */
            QToolTip {{
                background-color: {'#3D3D3D' if is_dark else 'white'};
                color: {text_color};
                border: 1px solid {'#505050' if is_dark else '#E0E0E0'};
                border-radius: 4px;
                padding: 4px;
            }}
        """
        app.setStyleSheet(stylesheet)


# ============================================================================
# TOAST NOTIFICATION WIDGET
# ============================================================================

class Toast(QFrame):
    """Widget de notification toast"""
    
    closed = pyqtSignal()
    
    def __init__(
        self,
        message: str,
        toast_type: str = "info",
        duration: int = 3000,
        parent: Optional[QWidget] = None
    ):
        super().__init__(parent)
        
        self.duration = duration
        self.toast_type = toast_type
        
        self.setup_ui(message)
        self.position_toast()
        
        # Auto-close timer
        if duration > 0:
            QTimer.singleShot(duration, self.close_with_animation)
    
    def setup_ui(self, message: str) -> None:
        """Configurer l'UI du toast"""
        self.setFrameShape(QFrame.Shape.StyledPanel)
        self.setFixedWidth(350)
        
        # Couleurs selon le type
        colors = {
            'info': (DesignSystemV2.INFO, '#E3F2FD'),
            'success': (DesignSystemV2.SUCCESS, '#E8F5E9'),
            'warning': (DesignSystemV2.WARNING, '#FFF3E0'),
            'error': (DesignSystemV2.ERROR, '#FFEBEE'),
        }
        
        icon_color, bg_color = colors.get(self.toast_type, colors['info'])
        
        is_dark = DesignSystemV2.get_current_theme() == Theme.DARK
        if is_dark:
            bg_color = icon_color.darker(150).name()
        
        self.setStyleSheet(f"""
            QFrame {{
                background-color: {bg_color};
                border-left: 4px solid {icon_color.name()};
                border-radius: 6px;
                padding: 12px;
            }}
        """)
        
        layout = QHBoxLayout(self)
        layout.setSpacing(DesignSystemV2.SPACING_SM)
        
        # Icon
        icon_map = {
            'info': 'ℹ️',
            'success': '✅',
            'warning': '⚠️',
            'error': '❌',
        }
        icon = QLabel(icon_map.get(self.toast_type, 'ℹ️'))
        icon.setFont(DesignSystemV2.FONT_HEADING3)
        layout.addWidget(icon)
        
        # Message
        msg_label = QLabel(message)
        msg_label.setFont(DesignSystemV2.FONT_BODY)
        msg_label.setWordWrap(True)
        layout.addWidget(msg_label, 1)
        
        # Close button
        close_btn = QPushButton("✕")
        close_btn.setFixedSize(20, 20)
        close_btn.setStyleSheet("""
            QPushButton {
                border: none;
                background: transparent;
                font-size: 12pt;
                font-weight: bold;
            }
            QPushButton:hover {
                background: rgba(0, 0, 0, 0.1);
                border-radius: 10px;
            }
        """)
        close_btn.clicked.connect(self.close_with_animation)
        layout.addWidget(close_btn)
        
        # Initial opacity for fade in
        self.setWindowOpacity(0)
    
    def position_toast(self) -> None:
        """Positionner le toast (coin supérieur droit)"""
        if self.parent():
            parent_rect = self.parent().geometry()
            x = parent_rect.width() - self.width() - 20
            y = 20
            self.move(x, y)
    
    def showEvent(self, event) -> None:
        """Animation d'apparition"""
        super().showEvent(event)
        DesignSystemV2.fade_in(self, DesignSystemV2.ANIMATION_DURATION_NORMAL)
    
    def close_with_animation(self) -> None:
        """Fermer avec animation"""
        DesignSystemV2.fade_out(
            self,
            DesignSystemV2.ANIMATION_DURATION_NORMAL,
            self.close
        )
    
    def closeEvent(self, event) -> None:
        """Émettre signal à la fermeture"""
        self.closed.emit()
        super().closeEvent(event)


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def show_toast(
    parent: QWidget,
    message: str,
    toast_type: str = "info",
    duration: int = 3000
) -> Toast:
    """
    Afficher un toast notification
    
    Args:
        parent: Widget parent
        message: Message à afficher
        toast_type: Type (info, success, warning, error)
        duration: Durée en ms (0 = permanent)
    
    Returns:
        Toast: Widget toast créé
    """
    toast = Toast(message, toast_type, duration, parent)
    toast.show()
    return toast
