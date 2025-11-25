"""
Service de Notification Avancé
Support: Toast, Desktop notifications, Email, SMS

Fonctionnalités:
- Toast notifications (PyQt6)
- Desktop notifications (système)
- Email notifications (SMTP)
- SMS notifications (API Twilio/autre)
- File d'attente de notifications
- Historique des notifications
"""
import logging
from typing import Optional, Dict, Any, List, Callable
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from PyQt6.QtWidgets import QWidget
from PyQt6.QtCore import QObject, pyqtSignal


logger = logging.getLogger(__name__)


class NotificationType(Enum):
    """Types de notifications"""
    INFO = "info"
    SUCCESS = "success"
    WARNING = "warning"
    ERROR = "error"


class NotificationChannel(Enum):
    """Canaux de notification"""
    TOAST = "toast"
    DESKTOP = "desktop"
    EMAIL = "email"
    SMS = "sms"
    ALL = "all"


@dataclass
class Notification:
    """Modèle de notification"""
    message: str
    notification_type: NotificationType
    channels: List[NotificationChannel]
    timestamp: datetime = field(default_factory=datetime.now)
    title: Optional[str] = None
    data: Dict[str, Any] = field(default_factory=dict)
    id: Optional[str] = None
    read: bool = False


class NotificationService(QObject):
    """Service centralisé de gestion des notifications"""
    
    # Signals
    notification_sent = pyqtSignal(Notification)
    notification_failed = pyqtSignal(Notification, str)
    
    def __init__(self):
        super().__init__()
        self._history: List[Notification] = []
        self._handlers: Dict[NotificationChannel, Callable] = {}
        self._max_history = 100
        
        # Configuration
        self._email_config: Optional[Dict[str, str]] = None
        self._sms_config: Optional[Dict[str, str]] = None
        
        logger.info("NotificationService initialisé")
    
    # ========================================================================
    # CONFIGURATION
    # ========================================================================
    
    def configure_email(
        self,
        smtp_host: str,
        smtp_port: int,
        username: str,
        password: str,
        from_email: str
    ) -> None:
        """
        Configurer les notifications email
        
        Args:
            smtp_host: Serveur SMTP
            smtp_port: Port SMTP
            username: Nom d'utilisateur
            password: Mot de passe
            from_email: Email expéditeur
        """
        self._email_config = {
            'smtp_host': smtp_host,
            'smtp_port': smtp_port,
            'username': username,
            'password': password,
            'from_email': from_email,
        }
        logger.info(f"Configuration email: {smtp_host}:{smtp_port}")
    
    def configure_sms(
        self,
        provider: str,
        api_key: str,
        api_secret: str,
        from_number: str
    ) -> None:
        """
        Configurer les notifications SMS
        
        Args:
            provider: Fournisseur (twilio, nexmo, etc.)
            api_key: Clé API
            api_secret: Secret API
            from_number: Numéro expéditeur
        """
        self._sms_config = {
            'provider': provider,
            'api_key': api_key,
            'api_secret': api_secret,
            'from_number': from_number,
        }
        logger.info(f"Configuration SMS: {provider}")
    
    def register_handler(
        self,
        channel: NotificationChannel,
        handler: Callable
    ) -> None:
        """
        Enregistrer un handler personnalisé pour un canal
        
        Args:
            channel: Canal de notification
            handler: Fonction de traitement
        """
        self._handlers[channel] = handler
        logger.info(f"Handler enregistré pour {channel.value}")
    
    # ========================================================================
    # NOTIFICATIONS
    # ========================================================================
    
    def notify(
        self,
        message: str,
        notification_type: NotificationType = NotificationType.INFO,
        channels: Optional[List[NotificationChannel]] = None,
        title: Optional[str] = None,
        **kwargs
    ) -> Notification:
        """
        Envoyer une notification
        
        Args:
            message: Message à afficher
            notification_type: Type de notification
            channels: Canaux à utiliser (None = toast uniquement)
            title: Titre optionnel
            **kwargs: Données supplémentaires
        
        Returns:
            Notification: Notification créée
        """
        if channels is None:
            channels = [NotificationChannel.TOAST]
        
        notification = Notification(
            message=message,
            notification_type=notification_type,
            channels=channels,
            title=title or notification_type.value.upper(),
            data=kwargs
        )
        
        # Ajouter à l'historique
        self._add_to_history(notification)
        
        # Envoyer sur chaque canal
        for channel in channels:
            try:
                self._send_to_channel(notification, channel)
            except Exception as e:
                logger.error(f"Erreur envoi notification sur {channel.value}: {e}")
                self.notification_failed.emit(notification, str(e))
        
        self.notification_sent.emit(notification)
        return notification
    
    def info(
        self,
        message: str,
        channels: Optional[List[NotificationChannel]] = None,
        **kwargs
    ) -> Notification:
        """Notification info"""
        return self.notify(
            message,
            NotificationType.INFO,
            channels,
            **kwargs
        )
    
    def success(
        self,
        message: str,
        channels: Optional[List[NotificationChannel]] = None,
        **kwargs
    ) -> Notification:
        """Notification succès"""
        return self.notify(
            message,
            NotificationType.SUCCESS,
            channels,
            **kwargs
        )
    
    def warning(
        self,
        message: str,
        channels: Optional[List[NotificationChannel]] = None,
        **kwargs
    ) -> Notification:
        """Notification avertissement"""
        return self.notify(
            message,
            NotificationType.WARNING,
            channels,
            **kwargs
        )
    
    def error(
        self,
        message: str,
        channels: Optional[List[NotificationChannel]] = None,
        **kwargs
    ) -> Notification:
        """Notification erreur"""
        return self.notify(
            message,
            NotificationType.ERROR,
            channels,
            **kwargs
        )
    
    # ========================================================================
    # TOAST NOTIFICATIONS
    # ========================================================================
    
    def toast(
        self,
        parent: QWidget,
        message: str,
        notification_type: NotificationType = NotificationType.INFO,
        duration: int = 3000
    ) -> Any:
        """
        Afficher un toast notification
        
        Args:
            parent: Widget parent
            message: Message à afficher
            notification_type: Type de notification
            duration: Durée en ms
        
        Returns:
            Toast widget
        """
        try:
            # Import ici pour éviter circular import
            from improved_code.design_system_v2 import show_toast
            
            return show_toast(
                parent,
                message,
                notification_type.value,
                duration
            )
        except ImportError:
            logger.warning("Module design_system_v2 non disponible pour toast")
            return None
    
    # ========================================================================
    # DESKTOP NOTIFICATIONS
    # ========================================================================
    
    def desktop(
        self,
        title: str,
        message: str,
        notification_type: NotificationType = NotificationType.INFO
    ) -> bool:
        """
        Afficher une notification desktop (système)
        
        Args:
            title: Titre de la notification
            message: Message
            notification_type: Type
        
        Returns:
            bool: True si succès
        """
        try:
            # Utiliser plyer pour notifications cross-platform
            from plyer import notification as plyer_notification
            
            # Icon selon le type
            icon_map = {
                NotificationType.INFO: 'info',
                NotificationType.SUCCESS: 'success',
                NotificationType.WARNING: 'warning',
                NotificationType.ERROR: 'error',
            }
            
            plyer_notification.notify(
                title=title,
                message=message,
                app_icon=None,  # Peut être personnalisé
                timeout=10,  # secondes
            )
            
            logger.info(f"Notification desktop envoyée: {title}")
            return True
            
        except ImportError:
            logger.warning("Module plyer non disponible pour desktop notifications")
            return False
        except Exception as e:
            logger.error(f"Erreur notification desktop: {e}")
            return False
    
    # ========================================================================
    # EMAIL NOTIFICATIONS
    # ========================================================================
    
    def email(
        self,
        to: str,
        subject: str,
        body: str,
        html: bool = False,
        attachments: Optional[List[str]] = None
    ) -> bool:
        """
        Envoyer une notification email
        
        Args:
            to: Email destinataire
            subject: Sujet
            body: Corps du message
            html: True si HTML
            attachments: Fichiers joints
        
        Returns:
            bool: True si succès
        """
        if not self._email_config:
            logger.error("Configuration email non définie")
            return False
        
        try:
            import smtplib
            from email.mime.text import MIMEText
            from email.mime.multipart import MIMEMultipart
            from email.mime.base import MIMEBase
            from email import encoders
            import os
            
            # Créer message
            msg = MIMEMultipart()
            msg['From'] = self._email_config['from_email']
            msg['To'] = to
            msg['Subject'] = subject
            
            # Corps
            content_type = 'html' if html else 'plain'
            msg.attach(MIMEText(body, content_type, 'utf-8'))
            
            # Pièces jointes
            if attachments:
                for filepath in attachments:
                    if os.path.exists(filepath):
                        with open(filepath, 'rb') as f:
                            part = MIMEBase('application', 'octet-stream')
                            part.set_payload(f.read())
                            encoders.encode_base64(part)
                            part.add_header(
                                'Content-Disposition',
                                f'attachment; filename={os.path.basename(filepath)}'
                            )
                            msg.attach(part)
            
            # Envoyer
            with smtplib.SMTP(
                self._email_config['smtp_host'],
                self._email_config['smtp_port']
            ) as server:
                server.starttls()
                server.login(
                    self._email_config['username'],
                    self._email_config['password']
                )
                server.send_message(msg)
            
            logger.info(f"Email envoyé à {to}: {subject}")
            return True
            
        except Exception as e:
            logger.error(f"Erreur envoi email: {e}")
            return False
    
    # ========================================================================
    # SMS NOTIFICATIONS
    # ========================================================================
    
    def sms(
        self,
        to: str,
        message: str
    ) -> bool:
        """
        Envoyer une notification SMS
        
        Args:
            to: Numéro de téléphone
            message: Message à envoyer
        
        Returns:
            bool: True si succès
        """
        if not self._sms_config:
            logger.error("Configuration SMS non définie")
            return False
        
        provider = self._sms_config['provider'].lower()
        
        try:
            if provider == 'twilio':
                return self._send_sms_twilio(to, message)
            elif provider == 'nexmo':
                return self._send_sms_nexmo(to, message)
            else:
                logger.error(f"Fournisseur SMS non supporté: {provider}")
                return False
                
        except Exception as e:
            logger.error(f"Erreur envoi SMS: {e}")
            return False
    
    def _send_sms_twilio(self, to: str, message: str) -> bool:
        """Envoyer SMS via Twilio"""
        try:
            from twilio.rest import Client
            
            client = Client(
                self._sms_config['api_key'],
                self._sms_config['api_secret']
            )
            
            message = client.messages.create(
                body=message,
                from_=self._sms_config['from_number'],
                to=to
            )
            
            logger.info(f"SMS Twilio envoyé à {to}: {message.sid}")
            return True
            
        except ImportError:
            logger.error("Module twilio non installé")
            return False
    
    def _send_sms_nexmo(self, to: str, message: str) -> bool:
        """Envoyer SMS via Nexmo/Vonage"""
        try:
            import nexmo
            
            client = nexmo.Client(
                key=self._sms_config['api_key'],
                secret=self._sms_config['api_secret']
            )
            
            response = client.send_message({
                'from': self._sms_config['from_number'],
                'to': to,
                'text': message,
            })
            
            if response['messages'][0]['status'] == '0':
                logger.info(f"SMS Nexmo envoyé à {to}")
                return True
            else:
                logger.error(f"Erreur Nexmo: {response['messages'][0]['error-text']}")
                return False
                
        except ImportError:
            logger.error("Module nexmo non installé")
            return False
    
    # ========================================================================
    # INTERNAL METHODS
    # ========================================================================
    
    def _send_to_channel(
        self,
        notification: Notification,
        channel: NotificationChannel
    ) -> None:
        """Envoyer notification sur un canal spécifique"""
        if channel in self._handlers:
            # Handler personnalisé
            self._handlers[channel](notification)
        elif channel == NotificationChannel.DESKTOP:
            self.desktop(
                notification.title or "Notification",
                notification.message,
                notification.notification_type
            )
        # Toast et Email/SMS nécessitent params supplémentaires
        # donc géré dans méthodes dédiées
    
    def _add_to_history(self, notification: Notification) -> None:
        """Ajouter notification à l'historique"""
        self._history.append(notification)
        
        # Limiter taille historique
        if len(self._history) > self._max_history:
            self._history = self._history[-self._max_history:]
    
    # ========================================================================
    # HISTORIQUE
    # ========================================================================
    
    def get_history(
        self,
        limit: Optional[int] = None,
        unread_only: bool = False
    ) -> List[Notification]:
        """
        Obtenir l'historique des notifications
        
        Args:
            limit: Nombre maximum de notifications
            unread_only: Seulement les non lues
        
        Returns:
            List[Notification]: Notifications
        """
        history = self._history
        
        if unread_only:
            history = [n for n in history if not n.read]
        
        if limit:
            history = history[-limit:]
        
        return history
    
    def mark_as_read(self, notification: Notification) -> None:
        """Marquer une notification comme lue"""
        notification.read = True
    
    def clear_history(self) -> None:
        """Effacer l'historique"""
        self._history.clear()
        logger.info("Historique notifications effacé")


# ============================================================================
# SINGLETON INSTANCE
# ============================================================================

_notification_service_instance: Optional[NotificationService] = None


def get_notification_service() -> NotificationService:
    """Obtenir l'instance singleton du service"""
    global _notification_service_instance
    
    if _notification_service_instance is None:
        _notification_service_instance = NotificationService()
    
    return _notification_service_instance
