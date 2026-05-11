import tkinter as tk
from tkinter import messagebox, filedialog
import os
import pickle
from core import MailerCore
from utils import validate_email, get_project_root, ensure_dir


class MailerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Professional Mailer")
        self.root.geometry("500x450")
        self.mailer = MailerCore()

        self.receivers = []
        self.attachments_dir = os.path.join(get_project_root(), "attachments")
        ensure_dir(self.attachments_dir)

        self._build_main_window()

    def _build_main_window(self):
        tk.Label(
            self.root, text="Управление рассылкой", font=("Arial", 14, "bold")
        ).pack(pady=10)

        tk.Button(
            self.root,
            text="Настроить аккаунт (SMTP)",
            width=30,
            command=self._open_account_window,
        ).pack(pady=5)
        tk.Button(
            self.root,
            text="Список получателей",
            width=30,
            command=self._open_receivers_window,
        ).pack(pady=5)

        tk.Label(self.root, text="Тема письма:").pack(pady=(10, 0))
        self.subject_entry = tk.Entry(self.root, width=50)
        self.subject_entry.pack()

        tk.Label(self.root, text="Текст письма:").pack(pady=(10, 0))
        self.body_text = tk.Text(self.root, width=50, height=8)
        self.body_text.pack(pady=5)

        tk.Button(
            self.root,
            text="ЗАПУСТИТЬ РАССЫЛКУ",
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self._start_delivery,
        ).pack(pady=20)

    def _open_account_window(self):
        acc_win = tk.Toplevel(self.root)
        acc_win.title("Настройки почты")
        acc_win.geometry("350x200")

        tk.Label(acc_win, text="Email:").pack()
        email_ent = tk.Entry(acc_win, width=30)
        email_ent.pack()

        tk.Label(acc_win, text="Пароль приложения:").pack()
        pass_ent = tk.Entry(acc_win, width=30, show="*")
        pass_ent.pack()

        def save_and_connect():
            err = self.mailer.login(email_ent.get(), pass_ent.get())
            if err:
                messagebox.showerror("Ошибка входа", err, parent=acc_win)
            else:
                messagebox.showinfo(
                    "Успех", "Подключение к SMTP установлено", parent=acc_win
                )
                acc_win.destroy()

        tk.Button(acc_win, text="Войти", command=save_and_connect).pack(pady=10)

    def _open_receivers_window(self):
        rec_win = tk.Toplevel(self.root)
        rec_win.title("Получатели")

        txt = tk.Text(rec_win, width=40, height=15)
        txt.pack(padx=10, pady=10)
        txt.insert("1.0", "\n".join(self.receivers))

        def save_list():
            raw_data = txt.get("1.0", tk.END).split("\n")
            self.receivers = [r.strip() for r in raw_data if validate_email(r.strip())]
            messagebox.showinfo(
                "Готово",
                f"Валидных адресов сохранено: {len(self.receivers)}",
                parent=rec_win,
            )
            rec_win.destroy()

        tk.Button(rec_win, text="Сохранить список", command=save_list).pack(pady=5)

    def _start_delivery(self):
        if not self.mailer.user_email:
            messagebox.showwarning(
                "Внимание", "Сначала настройте аккаунт!", parent=self.root
            )
            return

        if not self.receivers:
            messagebox.showwarning(
                "Внимание", "Список получателей пуст!", parent=self.root
            )
            return

        subject = self.subject_entry.get()
        body = self.body_text.get("1.0", tk.END)

        success_count = 0
        for addr in self.receivers:
            if self.mailer.send_mail(addr, subject, body, self.attachments_dir):
                success_count += 1

        messagebox.showinfo(
            "Рассылка завершена",
            f"Успешно отправлено: {success_count} из {len(self.receivers)}",
            parent=self.root,
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = MailerApp(root)
    root.mainloop()
