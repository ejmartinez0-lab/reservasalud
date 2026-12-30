import smtplib
from email.message import EmailMessage


class NotificadorSMTP:
    """La pasarela convierte cada correo en un SMS al número del destinatario."""

    def __init__(self, host: str, puerto: int):
        self._host = host
        self._puerto = puerto

    def avisar(self, telefono: str, asunto: str, texto: str) -> None:
        msg = EmailMessage()
        msg["From"] = "avisos@reservasalud.test"
        msg["To"] = telefono.lstrip("+") + "@sms.reservasalud.test"
        msg["Subject"] = asunto
        msg.set_content(texto)
        with smtplib.SMTP(self._host, self._puerto, timeout=10) as s:
            s.send_message(msg)
