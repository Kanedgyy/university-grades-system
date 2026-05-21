#!/usr/bin/env python3
"""
Учёт успеваемости студентов в ВУЗе
Курсовая работа по теме: «Проектирование базы данных „Успеваемость студентов в ВУЗе"»

Автор: NLP-Core-Team
Версия: 1.0

Запуск: python main.py
"""

import tkinter as tk
from gui import LoginWindow, MainWindow
from database import Database


def on_login_success(user_id: int, role: str, username: str):
    """Обработчик успешной авторизации."""
    # Закрыть окно авторизации
    login_window.destroy()

    # Создать главное окно
    main_app = MainWindow(user_id, role, username)
    main_app.run()


def main():
    """Точка входа в приложение."""
    # Проверка наличия базы данных
    db = Database()
    db.close()

    # Создание главного окна авторизации
    global login_window
    login_window = tk.Tk()
    login_window.protocol("WM_DELETE_WINDOW", lambda: exit(0))

    LoginWindow(login_window, on_login_success)

    # Запуск цикла событий
    login_window.mainloop()


if __name__ == "__main__":
    main()
