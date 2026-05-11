import smtplib
import json
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
from utils import get_project_root


class MailerCore:
    def __init__(self):
        self.server = None
        self.user_email = ""
        self.config = self._load_config()

    def _load_config(self):
        config_path = os.path.join(get_project_root(), "config.json")
        with open(config_path, "r") as f:
            return json.load(f)

    def login(self, email, password):
        domain = email.split("@")[-1]
        if domain not in self.config:
            return f"Домен {domain} не поддерживается"

        conf = self.config[domain]
        try:
            # Выбор метода подключения в зависимости от порта
            if conf["port"] == 465:
                self.server = smtplib.SMTP_SSL(conf["host"], conf["port"])
            else:
                self.server = smtplib.SMTP(conf["host"], conf["port"])
                self.server.starttls()

            self.server.login(email, password)
            self.user_email = email
            return None
        except Exception as e:
            return str(e)

    def send_mail(self, receiver, subject, body, attachments_path=None):
        msg = MIMEMultipart()
        msg["From"] = self.user_email
        msg["To"] = receiver
        msg["Subject"] = subject
        msg.attach(MIMEText(body, "plain"))

        if attachments_path and os.path.exists(attachments_path):
            for file in os.listdir(attachments_path):
                file_path = os.path.join(attachments_path, file)
                with open(file_path, "rb") as f:
                    part = MIMEApplication(f.read(), Name=file)
                    part["Content-Disposition"] = f'attachment; filename="{file}"'
                    msg.attach(part)

        try:
            self.server.send_message(msg)
            return True
        except Exception as e:
            print(f"Ошибка отправки на {receiver}: {e}")
            return False

    def quit(self):
        if self.server:
            self.server.quit()
