"""
Графический интерфейс приложения для учёта успеваемости студентов.
Используется библиотека tkinter для создания оконного интерфейса.
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
from database import Database


class LoginWindow:
    """Окно авторизации."""

    def __init__(self, root, on_login_success):
        self.root = root
        self.on_login_success = on_login_success
        self.db = Database()

        # Центрирование окна
        root.title("Учёт успеваемости студентов - Авторизация")
        root.geometry("400x300")
        root.resizable(False, False)

        self._create_widgets()

    def _create_widgets(self):
        """Создание элементов интерфейса."""
        # Заголовок
        title_label = tk.Label(
            self.root,
            text="Система учёта успеваемости",
            font=("Arial", 16, "bold")
        )
        title_label.pack(pady=20)

        subtitle_label = tk.Label(
            self.root,
            text="Вход в систему",
            font=("Arial", 12)
        )
        subtitle_label.pack(pady=5)

        # Фрейм для формы
        form_frame = tk.Frame(self.root)
        form_frame.pack(pady=20)

        # Логин
        tk.Label(form_frame, text="Логин:", font=("Arial", 11)).grid(
            row=0, column=0, padx=10, pady=10, sticky="e"
        )
        self.login_entry = tk.Entry(form_frame, width=25, font=("Arial", 11))
        self.login_entry.grid(row=0, column=1, padx=10, pady=10)
        self.login_entry.focus()

        # Пароль
        tk.Label(form_frame, text="Пароль:", font=("Arial", 11)).grid(
            row=1, column=0, padx=10, pady=10, sticky="e"
        )
        self.password_entry = tk.Entry(
            form_frame, width=25, font=("Arial", 11), show="*"
        )
        self.password_entry.grid(row=1, column=1, padx=10, pady=10)

        # Кнопка входа
        login_button = tk.Button(
            self.root,
            text="Войти",
            command=self._login,
            width=15,
            font=("Arial", 11),
            bg="#4CAF50",
            fg="white"
        )
        login_button.pack(pady=15)

        # Информация о пользователях
        info_label = tk.Label(
            self.root,
            text="Демо-логины: admin/admin123, teacher/teacher123, guest/guest123",
            font=("Arial", 9),
            fg="gray"
        )
        info_label.pack(pady=10)

        # Обработка Enter
        self.root.bind("<Return>", lambda e: self._login())

    def _login(self):
        """Обработка входа."""
        username = self.login_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password:
            messagebox.showerror("Ошибка", "Введите логин и пароль!")
            return

        result = self.db.authenticate(username, password)

        if result:
            user_id, role = result
            self.on_login_success(user_id, role, username)
        else:
            messagebox.showerror("Ошибка", "Неверный логин или пароль!")


class MainWindow:
    """Главное окно приложения."""

    def __init__(self, user_id: int, role: str, username: str):
        self.user_id = user_id
        self.role = role
        self.username = username
        self.db = Database()

        self.root = tk.Tk()
        self.root.title("Система учёта успеваемости студентов")
        self.root.geometry("1000x700")

        self._setup_ui()

    def _setup_ui(self):
        """Настройка интерфейса."""
        # Верхняя панель с информацией о пользователе
        top_frame = tk.Frame(self.root, bg="#2196F3", pady=10)
        top_frame.pack(fill="x")

        tk.Label(
            top_frame,
            text=f"Пользователь: {self.username} ({self.role})",
            font=("Arial", 11),
            fg="white",
            bg="#2196F3"
        ).pack(side="left", padx=20)

        tk.Button(
            top_frame,
            text="Выход",
            command=self._logout,
            bg="#f44336",
            fg="white",
            width=10
        ).pack(side="right", padx=20)

        tk.Button(
            top_frame,
            text="Резервная копия",
            command=self._backup,
            bg="#4CAF50",
            fg="white",
            width=15
        ).pack(side="right", padx=10)

        # Панель вкладок
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        # Создание вкладок
        self.students_frame = tk.Frame(notebook, bg="white")
        self.teachers_frame = tk.Frame(notebook, bg="white")
        self.disciplines_frame = tk.Frame(notebook, bg="white")
        self.grades_frame = tk.Frame(notebook, bg="white")
        self.reports_frame = tk.Frame(notebook, bg="white")

        notebook.add(self.students_frame, text="Студенты")
        notebook.add(self.teachers_frame, text="Преподаватели")
        notebook.add(self.disciplines_frame, text="Дисциплины")
        notebook.add(self.grades_frame, text="Оценки")
        notebook.add(self.reports_frame, text="Отчёты")

        # Заполнение вкладок
        self._setup_students_tab()
        self._setup_teachers_tab()
        self._setup_disciplines_tab()
        self._setup_grades_tab()
        self._setup_reports_tab()

    def _logout(self):
        """Выход из системы."""
        if messagebox.askyesno("Выход", "Вы действительно хотите выйти?"):
            self.db.close()
            self.root.quit()

    def _backup(self):
        """Создание резервной копии."""
        file_path = filedialog.asksaveasfilename(
            defaultextension=".db",
            filetypes=[("SQLite Database", "*.db"), ("All Files", "*.*")]
        )
        if file_path:
            if self.db.backup_database(file_path):
                messagebox.showinfo("Успех", f"Резервная копия создана:\n{file_path}")
            else:
                messagebox.showerror("Ошибка", "Не удалось создать резервную копию!")

    # ==================== ВКЛАДКА СТУДЕНТЫ ====================

    def _setup_students_tab(self):
        """Настройка вкладки студентов."""
        # Верхняя панель с кнопками
        btn_frame = tk.Frame(self.students_frame)
        btn_frame.pack(fill="x", padx=10, pady=10)

        # Кнопки действий (доступны только админу и преподавателю)
        can_edit = self.role in ('admin', 'teacher')

        if can_edit:
            tk.Button(
                btn_frame,
                text="Добавить",
                command=self._add_student,
                width=12,
                bg="#4CAF50",
                fg="white"
            ).pack(side="left", padx=5)

            tk.Button(
                btn_frame,
                text="Редактировать",
                command=self._edit_student,
                width=12,
                bg="#2196F3",
                fg="white"
            ).pack(side="left", padx=5)

            tk.Button(
                btn_frame,
                text="Удалить",
                command=self._delete_student,
                width=12,
                bg="#f44336",
                fg="white"
            ).pack(side="left", padx=5)

        # Поиск
        tk.Label(btn_frame, text="Поиск:").pack(side="left", padx=20)
        self.student_search_var = tk.StringVar()
        self.student_search_var.trace('w', lambda *args: self._filter_students_autocomplete())
        student_search_entry = tk.Entry(btn_frame, textvariable=self.student_search_var, width=30)
        student_search_entry.pack(side="left", padx=5)

        # Автодополнение для студентов
        self.student_autocomplete_listbox = None

        # Фильтр по группе
        tk.Label(btn_frame, text="Группа:").pack(side="left", padx=20)
        self.student_group_var = tk.StringVar(value="Все")
        self.student_group_combo = ttk.Combobox(
            btn_frame,
            textvariable=self.student_group_var,
            width=15,
            state="readonly"
        )
        self.student_group_combo.pack(side="left", padx=5)
        self._update_group_combo()

        # Таблица студентов
        columns = ("ID", "ФИО", "Группа", "Специальность", "Факультет", "Телефон", "Email")
        self.students_tree = ttk.Treeview(
            self.students_frame,
            columns=columns,
            show="headings",
            height=20
        )

        # Настройка заголовков
        self.students_tree.heading("ID", text="ID")
        self.students_tree.heading("ФИО", text="ФИО")
        self.students_tree.heading("Группа", text="Группа")
        self.students_tree.heading("Специальность", text="Специальность")
        self.students_tree.heading("Факультет", text="Факультет")
        self.students_tree.heading("Телефон", text="Телефон")
        self.students_tree.heading("Email", text="Email")

        # Настройка ширины колонок
        self.students_tree.column("ID", width=50)
        self.students_tree.column("ФИО", width=200)
        self.students_tree.column("Группа", width=100)
        self.students_tree.column("Специальность", width=150)
        self.students_tree.column("Факультет", width=150)
        self.students_tree.column("Телефон", width=120)
        self.students_tree.column("Email", width=150)

        # Скроллбары
        y_scroll = ttk.Scrollbar(self.students_frame, orient="vertical", command=self.students_tree.yview)
        x_scroll = ttk.Scrollbar(self.students_frame, orient="horizontal", command=self.students_tree.xview)
        self.students_tree.configure(yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set)

        self.students_tree.pack(side="left", fill="both", expand=True)
        y_scroll.pack(side="right", fill="y")
        x_scroll.pack(side="bottom", fill="x")

        # Обработчик двойного клика
        self.students_tree.bind("<Double-1>", lambda e: self._edit_student())

        # Загрузка данных
        self._load_students()

    def _filter_students_autocomplete(self, *args):
        """Автодополнение при вводе поиска студентов."""
        search_text = self.student_search_var.get().strip().lower()
        
        # Удалить старое окно автодополнения если есть
        if hasattr(self, 'student_autocomplete_frame') and self.student_autocomplete_frame:
            try:
                self.student_autocomplete_frame.destroy()
            except:
                pass
        
        if not search_text or len(search_text) < 1:
            self._load_students()
            return

        # Найти подходящие студенты
        all_students = self.db.get_students()
        matches = []
        for student in all_students:
            full_name = f"{student['last_name']} {student['first_name']} {student['patronymic']}".lower()
            if search_text in full_name:
                matches.append({
                    'name': f"{student['last_name']} {student['first_name']} {student['patronymic']}",
                    'id': student['id']
                })
        
        if matches:
            # Создать окно автодополнения
            entry = getattr(self, 'student_search_entry', None)
            if entry:
                self.student_autocomplete_frame = tk.Frame(self.students_frame, bg='white', relief='solid', bd=1)
                self.student_autocomplete_frame.place(x=entry.winfo_rootx(), y=entry.winfo_rooty() + entry.winfo_height(), width=300, height=min(len(matches) * 25, 250))
                
                for match in matches[:10]:
                    lbl = tk.Label(self.student_autocomplete_frame, text=match['name'], bg='white', anchor='w', padx=5, cursor='hand2')
                    lbl.pack(fill='x')
                    lbl.bind("<Enter>", lambda e, m=match: lbl.config(bg='#d0e7ff'))
                    lbl.bind("<Leave>", lambda e: getattr(e.widget, 'config', lambda **kw: None)(bg='white'))
                    lbl.bind("<Button-1>", lambda e, m=match: self._select_student_autocomplete(m))
        else:
            self._load_students()
            return

        self._load_students()
    
    def _select_student_autocomplete(self, match):
        """Выбор студента из автодополнения."""
        self.student_search_var.set(match['name'])
        if hasattr(self, 'student_autocomplete_frame') and self.student_autocomplete_frame:
            try:
                self.student_autocomplete_frame.destroy()
            except:
                pass
        self._load_students()
    
    def _filter_teachers_autocomplete(self, *args):
        """Автодополнение при вводе поиска преподавателей."""
        search_text = self.teacher_search_var.get().strip().lower()
        
        if hasattr(self, 'teacher_autocomplete_frame') and self.teacher_autocomplete_frame:
            try:
                self.teacher_autocomplete_frame.destroy()
            except:
                pass
        
        if not search_text or len(search_text) < 1:
            self._load_teachers()
            return
        
        all_teachers = self.db.get_teachers()
        matches = []
        for teacher in all_teachers:
            full_name = f"{teacher['last_name']} {teacher['first_name']} {teacher['patronymic']}".lower()
            if search_text in full_name:
                matches.append({
                    'name': f"{teacher['last_name']} {teacher['first_name']} {teacher['patronymic']}",
                    'id': teacher['id']
                })
        
        if matches:
            entry = getattr(self, 'teacher_search_entry', None)
            if entry:
                self.teacher_autocomplete_frame = tk.Frame(self.teachers_frame, bg='white', relief='solid', bd=1)
                self.teacher_autocomplete_frame.place(x=entry.winfo_rootx(), y=entry.winfo_rooty() + entry.winfo_height(), width=300, height=min(len(matches) * 25, 250))
                
                for match in matches[:10]:
                    lbl = tk.Label(self.teacher_autocomplete_frame, text=match['name'], bg='white', anchor='w', padx=5, cursor='hand2')
                    lbl.pack(fill='x')
                    lbl.bind("<Enter>", lambda e, m=match: lbl.config(bg='#d0e7ff'))
                    lbl.bind("<Leave>", lambda e: getattr(e.widget, 'config', lambda **kw: None)(bg='white'))
                    lbl.bind("<Button-1>", lambda e, m=match: self._select_teacher_autocomplete(m))
        else:
            self._load_teachers()
            return
        
        self._load_teachers()
    
    def _select_teacher_autocomplete(self, match):
        """Выбор преподавателя из автодополнения."""
        self.teacher_search_var.set(match['name'])
        if hasattr(self, 'teacher_autocomplete_frame') and self.teacher_autocomplete_frame:
            try:
                self.teacher_autocomplete_frame.destroy()
            except:
                pass
        self._load_teachers()
    
    def _filter_disciplines_autocomplete(self, *args):
        """Автодополнение при вводе поиска дисциплин."""
        search_text = self.discipline_search_var.get().strip().lower()
        
        if hasattr(self, 'discipline_autocomplete_frame') and self.discipline_autocomplete_frame:
            try:
                self.discipline_autocomplete_frame.destroy()
            except:
                pass
        
        if not search_text or len(search_text) < 1:
            self._load_disciplines()
            return
        
        all_disciplines = self.db.get_disciplines()
        matches = []
        for disc in all_disciplines:
            if search_text in disc['name'].lower():
                matches.append({
                    'name': disc['name'],
                    'id': disc['id']
                })
        
        if matches:
            entry = getattr(self, 'discipline_search_entry', None)
            if entry:
                self.discipline_autocomplete_frame = tk.Frame(self.disciplines_frame, bg='white', relief='solid', bd=1)
                self.discipline_autocomplete_frame.place(x=entry.winfo_rootx(), y=entry.winfo_rooty() + entry.winfo_height(), width=300, height=min(len(matches) * 25, 250))
                
                for match in matches[:10]:
                    lbl = tk.Label(self.discipline_autocomplete_frame, text=match['name'], bg='white', anchor='w', padx=5, cursor='hand2')
                    lbl.pack(fill='x')
                    lbl.bind("<Enter>", lambda e, m=match: lbl.config(bg='#d0e7ff'))
                    lbl.bind("<Leave>", lambda e: getattr(e.widget, 'config', lambda **kw: None)(bg='white'))
                    lbl.bind("<Button-1>", lambda e, m=match: self._select_discipline_autocomplete(m))
        else:
            self._load_disciplines()
            return
        
        self._load_disciplines()
    
    def _select_discipline_autocomplete(self, match):
        """Выбор дисциплины из автодополнения."""
        self.discipline_search_var.set(match['name'])
        if hasattr(self, 'discipline_autocomplete_frame') and self.discipline_autocomplete_frame:
            try:
                self.discipline_autocomplete_frame.destroy()
            except:
                pass
        self._load_disciplines()
        """Обновление списка групп в комбобоксе."""
        groups = self.db.get_groups()
        group_names = ["Все"] + [f"{g['name']} ({g['year']})" for g in groups]
        self.student_group_combo['values'] = group_names

    def _update_group_combo(self):
        """Обновление списка групп в комбобоксе."""
        groups = self.db.get_groups()
        group_names = ["Все"] + [f"{g['name']} ({g['year']})" for g in groups]
        self.student_group_combo['values'] = group_names

    def _load_students(self):
        """Загрузка списка студентов."""
        # Очистка таблицы
        for item in self.students_tree.get_children():
            self.students_tree.delete(item)

        # Получение фильтра группы
        group_text = self.student_group_var.get()
        group_id = None
        if group_text != "Все":
            group_name = group_text.split(" (")[0]
            groups = self.db.get_groups()
            for g in groups:
                if g['name'] == group_name:
                    group_id = g['id']
                    break

        # Загрузка студентов
        students = self.db.get_students(
            search=self.student_search_var.get(),
            group_id=group_id
        )

        for student in students:
            full_name = f"{student['last_name']} {student['first_name']} {student['patronymic']}"
            self.students_tree.insert("", "end", values=(
                student['id'],
                full_name,
                student.get('group_name', ''),
                student.get('specialty_name', ''),
                student.get('faculty_name', ''),
                student.get('phone', ''),
                student.get('email', '')
            ))

    def _add_student(self):
        """Добавление студента."""
        dialog = StudentDialog(self.root, self.db, is_edit=False)
        if dialog.result:
            self._load_students()
            self._update_group_combo()

    def _edit_student(self):
        """Редактирование студента."""
        selection = self.students_tree.selection()
        if not selection:
            messagebox.showwarning("Внимание", "Выберите студента!")
            return

        item = self.students_tree.item(selection[0])
        student_id = item['values'][0]
        student = self.db.get_student(student_id)

        if student:
            dialog = StudentDialog(self.root, self.db, is_edit=True, student=student)
            if dialog.result:
                self._load_students()

    def _delete_student(self):
        """Удаление студента."""
        selection = self.students_tree.selection()
        if not selection:
            messagebox.showwarning("Внимание", "Выберите студента!")
            return

        if messagebox.askyesno("Подтверждение", "Вы уверены, что хотите удалить студента?"):
            item = self.students_tree.item(selection[0])
            student_id = item['values'][0]
            self.db.delete_student(student_id)
            self._load_students()

    # ==================== ВКЛАДКА ПРЕПОДАВАТЕЛИ ====================

    def _setup_teachers_tab(self):
        """Настройка вкладки преподавателей."""
        can_edit = self.role in ('admin', 'teacher')

        # Верхняя панель
        btn_frame = tk.Frame(self.teachers_frame)
        btn_frame.pack(fill="x", padx=10, pady=10)

        if can_edit:
            tk.Button(
                btn_frame,
                text="Добавить",
                command=self._add_teacher,
                width=12,
                bg="#4CAF50",
                fg="white"
            ).pack(side="left", padx=5)

            tk.Button(
                btn_frame,
                text="Редактировать",
                command=self._edit_teacher,
                width=12,
                bg="#2196F3",
                fg="white"
            ).pack(side="left", padx=5)

            tk.Button(
                btn_frame,
                text="Удалить",
                command=self._delete_teacher,
                width=12,
                bg="#f44336",
                fg="white"
            ).pack(side="left", padx=5)

        # Поиск
        tk.Label(btn_frame, text="Поиск:").pack(side="left", padx=20)
        self.teacher_search_var = tk.StringVar()
        self.teacher_search_var.trace('w', lambda *args: self._filter_teachers_autocomplete())
        teacher_search_entry = tk.Entry(btn_frame, textvariable=self.teacher_search_var, width=30)
        teacher_search_entry.pack(side="left", padx=5)

        # Автодополнение для преподавателей
        self.teacher_autocomplete_listbox = None

        # Таблица
        columns = ("ID", "ФИО", "Должность", "Телефон", "Email")
        self.teachers_tree = ttk.Treeview(
            self.teachers_frame,
            columns=columns,
            show="headings",
            height=20
        )

        self.teachers_tree.heading("ID", text="ID")
        self.teachers_tree.heading("ФИО", text="ФИО")
        self.teachers_tree.heading("Должность", text="Должность")
        self.teachers_tree.heading("Телефон", text="Телефон")
        self.teachers_tree.heading("Email", text="Email")

        self.teachers_tree.column("ID", width=50)
        self.teachers_tree.column("ФИО", width=250)
        self.teachers_tree.column("Должность", width=150)
        self.teachers_tree.column("Телефон", width=120)
        self.teachers_tree.column("Email", width=200)

        self.teachers_tree.pack(fill="both", expand=True)

        self.teachers_tree.bind("<Double-1>", lambda e: self._edit_teacher())

        self._load_teachers()

    def _load_teachers(self):
        """Загрузка списка преподавателей."""
        for item in self.teachers_tree.get_children():
            self.teachers_tree.delete(item)

        teachers = self.db.get_teachers(search=self.teacher_search_var.get())

        for teacher in teachers:
            full_name = f"{teacher['last_name']} {teacher['first_name']} {teacher['patronymic']}"
            self.teachers_tree.insert("", "end", values=(
                teacher['id'],
                full_name,
                teacher.get('position', ''),
                teacher.get('phone', ''),
                teacher.get('email', '')
            ))

    def _add_teacher(self):
        """Добавление преподавателя."""
        dialog = TeacherDialog(self.root, self.db, is_edit=False)
        if dialog.result:
            self._load_teachers()

    def _edit_teacher(self):
        """Редактирование преподавателя."""
        selection = self.teachers_tree.selection()
        if not selection:
            messagebox.showwarning("Внимание", "Выберите преподавателя!")
            return

        item = self.teachers_tree.item(selection[0])
        teacher_id = item['values'][0]
        teacher = self.db.get_teacher(teacher_id)

        if teacher:
            dialog = TeacherDialog(self.root, self.db, is_edit=True, teacher=teacher)
            if dialog.result:
                self._load_teachers()

    def _delete_teacher(self):
        """Удаление преподавателя."""
        selection = self.teachers_tree.selection()
        if not selection:
            messagebox.showwarning("Внимание", "Выберите преподавателя!")
            return

        if messagebox.askyesno("Подтверждение", "Вы уверены, что хотите удалить преподавателя?"):
            item = self.teachers_tree.item(selection[0])
            teacher_id = item['values'][0]
            self.db.delete_teacher(teacher_id)
            self._load_teachers()

    # ==================== ВКЛАДКА ДИСЦИПЛИНЫ ====================

    def _setup_disciplines_tab(self):
        """Настройка вкладки дисциплин."""
        can_edit = self.role in ('admin', 'teacher')

        # Верхняя панель
        btn_frame = tk.Frame(self.disciplines_frame)
        btn_frame.pack(fill="x", padx=10, pady=10)

        if can_edit:
            tk.Button(
                btn_frame,
                text="Добавить",
                command=self._add_discipline,
                width=12,
                bg="#4CAF50",
                fg="white"
            ).pack(side="left", padx=5)

            tk.Button(
                btn_frame,
                text="Редактировать",
                command=self._edit_discipline,
                width=12,
                bg="#2196F3",
                fg="white"
            ).pack(side="left", padx=5)

            tk.Button(
                btn_frame,
                text="Удалить",
                command=self._delete_discipline,
                width=12,
                bg="#f44336",
                fg="white"
            ).pack(side="left", padx=5)

        # Поиск
        tk.Label(btn_frame, text="Поиск:").pack(side="left", padx=20)
        self.discipline_search_var = tk.StringVar()
        self.discipline_search_var.trace('w', lambda *args: self._filter_disciplines_autocomplete())
        discipline_search_entry = tk.Entry(btn_frame, textvariable=self.discipline_search_var, width=30)
        discipline_search_entry.pack(side="left", padx=5)

        # Автодополнение для дисциплин
        self.discipline_autocomplete_listbox = None

        # Таблица
        columns = ("ID", "Название", "Код", "Зачётные единицы")
        self.disciplines_tree = ttk.Treeview(
            self.disciplines_frame,
            columns=columns,
            show="headings",
            height=20
        )

        self.disciplines_tree.heading("ID", text="ID")
        self.disciplines_tree.heading("Название", text="Название")
        self.disciplines_tree.heading("Код", text="Код")
        self.disciplines_tree.heading("Зачётные единицы", text="Зачётные единицы")

        self.disciplines_tree.column("ID", width=50)
        self.disciplines_tree.column("Название", width=400)
        self.disciplines_tree.column("Код", width=100)
        self.disciplines_tree.column("Зачётные единицы", width=100)

        self.disciplines_tree.pack(fill="both", expand=True)

        self.disciplines_tree.bind("<Double-1>", lambda e: self._edit_discipline())

        self._load_disciplines()

    def _load_disciplines(self):
        """Загрузка списка дисциплин."""
        for item in self.disciplines_tree.get_children():
            self.disciplines_tree.delete(item)

        disciplines = self.db.get_disciplines(search=self.discipline_search_var.get())

        for disc in disciplines:
            self.disciplines_tree.insert("", "end", values=(
                disc['id'],
                disc['name'],
                disc.get('code', ''),
                disc.get('credits', '')
            ))

    def _add_discipline(self):
        """Добавление дисциплины."""
        dialog = DisciplineDialog(self.root, self.db, is_edit=False)
        if dialog.result:
            self._load_disciplines()

    def _edit_discipline(self):
        """Редактирование дисциплины."""
        selection = self.disciplines_tree.selection()
        if not selection:
            messagebox.showwarning("Внимание", "Выберите дисциплину!")
            return

        item = self.disciplines_tree.item(selection[0])
        discipline_id = item['values'][0]
        discipline = self.db.get_discipline(discipline_id)

        if discipline:
            dialog = DisciplineDialog(self.root, self.db, is_edit=True, discipline=discipline)
            if dialog.result:
                self._load_disciplines()

    def _delete_discipline(self):
        """Удаление дисциплины."""
        selection = self.disciplines_tree.selection()
        if not selection:
            messagebox.showwarning("Внимание", "Выберите дисциплину!")
            return

        if messagebox.askyesno("Подтверждение", "Вы уверены, что хотите удалить дисциплину?"):
            item = self.disciplines_tree.item(selection[0])
            discipline_id = item['values'][0]
            self.db.delete_discipline(discipline_id)
            self._load_disciplines()

    # ==================== ВКЛАДКА ОЦЕНКИ ====================

    def _setup_grades_tab(self):
        """Настройка вкладки оценок."""
        can_edit = self.role in ('admin', 'teacher')

        # Верхняя панель с фильтрами
        filter_frame = tk.Frame(self.grades_frame)
        filter_frame.pack(fill="x", padx=10, pady=10)

        # Фильтр по студенту
        tk.Label(filter_frame, text="Студент:").pack(side="left", padx=5)
        self.grade_student_var = tk.StringVar()
        self.grade_student_var.trace('w', lambda *args: self._load_grades())
        self.grade_student_combo = ttk.Combobox(
            filter_frame,
            textvariable=self.grade_student_var,
            width=25,
            state="readonly"
        )
        self.grade_student_combo.pack(side="left", padx=5)
        self._update_student_combo()

        # Фильтр по дисциплине
        tk.Label(filter_frame, text="Дисциплина:").pack(side="left", padx=10)
        self.grade_discipline_var = tk.StringVar()
        self.grade_discipline_var.trace('w', lambda *args: self._load_grades())
        self.grade_discipline_combo = ttk.Combobox(
            filter_frame,
            textvariable=self.grade_discipline_var,
            width=25,
            state="readonly"
        )
        self.grade_discipline_combo.pack(side="left", padx=5)
        self._update_discipline_combo()

        # Фильтр по семестру
        tk.Label(filter_frame, text="Семестр:").pack(side="left", padx=10)
        self.grade_semester_var = tk.StringVar()
        self.grade_semester_var.trace('w', lambda *args: self._load_grades())
        self.grade_semester_combo = ttk.Combobox(
            filter_frame,
            textvariable=self.grade_semester_var,
            width=20,
            state="readonly"
        )
        self.grade_semester_combo.pack(side="left", padx=5)
        self._update_semester_combo()

        tk.Button(
            filter_frame,
            text="Применить",
            command=self._load_grades,
            width=10
        ).pack(side="left", padx=20)

        # Кнопки действий
        btn_frame = tk.Frame(self.grades_frame)
        btn_frame.pack(fill="x", padx=10, pady=5)

        if can_edit:
            tk.Button(
                btn_frame,
                text="Добавить оценку",
                command=self._add_grade,
                width=15,
                bg="#4CAF50",
                fg="white"
            ).pack(side="left", padx=5)

            tk.Button(
                btn_frame,
                text="Редактировать",
                command=self._edit_grade,
                width=15,
                bg="#2196F3",
                fg="white"
            ).pack(side="left", padx=5)

        tk.Button(
            btn_frame,
            text="Удалить",
            command=self._delete_grade,
            width=15,
            bg="#f44336",
            fg="white"
        ).pack(side="left", padx=5)

        columns = ("ID", "Студент", "Дисциплина", "Семестр", "Тип", "Оценка", "Дата", "Комментарий")
        self.grades_tree = ttk.Treeview(
            self.grades_frame,
            columns=columns,
            show="headings",
            height=15
        )

        self.grades_tree.heading("ID", text="ID")
        self.grades_tree.heading("Студент", text="Студент")
        self.grades_tree.heading("Дисциплина", text="Дисциплина")
        self.grades_tree.heading("Семестр", text="Семестр")
        self.grades_tree.heading("Тип", text="Тип")
        self.grades_tree.heading("Оценка", text="Оценка")
        self.grades_tree.heading("Дата", text="Дата")
        self.grades_tree.heading("Комментарий", text="Комментарий")

        self.grades_tree.column("ID", width=50)
        self.grades_tree.column("Студент", width=150)
        self.grades_tree.column("Дисциплина", width=140)
        self.grades_tree.column("Семестр", width=110)
        self.grades_tree.column("Тип", width=80)
        self.grades_tree.column("Оценка", width=70)
        self.grades_tree.column("Дата", width=100)
        self.grades_tree.column("Комментарий", width=150)

        self.grades_tree.pack(fill="both", expand=True)

        self.grades_tree.bind("<Double-1>", lambda e: self._edit_grade())

        self._load_grades()

    def _update_student_combo(self):
        """Обновление списка студентов."""
        students = self.db.get_students()
        student_names = ["Все"] + [
            f"{s['id']}: {s['last_name']} {s['first_name']} {s['patronymic']}"
            for s in students
        ]
        self.grade_student_combo['values'] = student_names

    def _update_discipline_combo(self):
        """Обновление списка дисциплин."""
        disciplines = self.db.get_disciplines()
        disc_names = ["Все"] + [
            f"{d['id']}: {d['name']}" for d in disciplines
        ]
        self.grade_discipline_combo['values'] = disc_names

    def _update_semester_combo(self):
        """Обновление списка семестров."""
        semesters = self.db.get_semesters()
        sem_names = ["Все"] + [
            f"{s['id']}: {s['name']}" for s in semesters
        ]
        self.grade_semester_combo['values'] = sem_names

    def _load_grades(self):
        """Загрузка оценок с фильтрами."""
        for item in self.grades_tree.get_children():
            self.grades_tree.delete(item)

        # Парсинг фильтров
        student_id = None
        discipline_id = None
        semester_id = None

        student_text = self.grade_student_var.get()
        if student_text and student_text != "Все":
            student_id = int(student_text.split(":")[0])

        disc_text = self.grade_discipline_var.get()
        if disc_text and disc_text != "Все":
            discipline_id = int(disc_text.split(":")[0])

        sem_text = self.grade_semester_var.get()
        if sem_text and sem_text != "Все":
            semester_id = int(sem_text.split(":")[0])

        grades = self.db.get_grades(
            student_id=student_id,
            discipline_id=discipline_id,
            semester_id=semester_id
        )

        for grade in grades:
            self.grades_tree.insert("", "end", values=(
                grade['id'],
                grade.get('student_name', ''),
                grade.get('discipline_name', ''),
                grade.get('semester_name', ''),
                grade.get('grade_type_text', ''),
                grade.get('grade_text', ''),
                grade['date_eval'],
                grade.get('comment', '')
            ))

    def _add_grade(self):
        """Добавление оценки."""
        dialog = GradeDialog(self.root, self.db)
        if dialog.result:
            self._load_grades()

    def _edit_grade(self):
        """Редактирование оценки."""
        selection = self.grades_tree.selection()
        if not selection:
            messagebox.showwarning("Внимание", "Выберите оценку для редактирования!")
            return

        item = self.grades_tree.item(selection[0])
        grade_id = item['values'][0]
        grade = self.db.get_grade(grade_id)

        if grade:
            dialog = GradeDialog(self.root, self.db, is_edit=True, grade=grade)
            if dialog.result:
                self._load_grades()

    def _delete_grade(self):
        """Удаление оценки."""
        selection = self.grades_tree.selection()
        if not selection:
            messagebox.showwarning("Внимание", "Выберите оценку для удаления!")
            return

        if messagebox.askyesno("Подтверждение", "Вы уверены, что хотите удалить эту оценку?"):
            item = self.grades_tree.item(selection[0])
            grade_id = item['values'][0]
            self.db.delete_grade(grade_id)
            self._load_grades()

    # ==================== ВКЛАДКА ОТЧЁТЫ ====================

    def _setup_reports_tab(self):
        """Настройка вкладки отчётов."""
        # Панель выбора семестра
        semester_frame = tk.Frame(self.reports_frame)
        semester_frame.pack(fill="x", padx=10, pady=10)

        tk.Label(semester_frame, text="Семестр для отчёта:").pack(side="left", padx=5)
        self.report_semester_var = tk.StringVar()
        self.report_semester_combo = ttk.Combobox(
            semester_frame,
            textvariable=self.report_semester_var,
            width=25,
            state="readonly"
        )
        self.report_semester_combo.pack(side="left", padx=5)
        self._update_report_semester_combo()

        tk.Button(
            semester_frame,
            text="Сформировать отчёт",
            command=self._generate_report,
            width=18
        ).pack(side="left", padx=20)

        # Кнопки отчётов
        btn_frame = tk.Frame(self.reports_frame)
        btn_frame.pack(fill="x", padx=10, pady=10)

        tk.Button(
            btn_frame,
            text="Должники",
            command=self._show_debtors,
            width=15
        ).pack(side="left", padx=5)

        tk.Button(
            btn_frame,
            text="Ср. балл по группе",
            command=self._show_group_avg,
            width=18
        ).pack(side="left", padx=5)

        tk.Button(
            btn_frame,
            text="Ср. балл по дисциплине",
            command=self._show_discipline_avg,
            width=22
        ).pack(side="left", padx=5)

        tk.Button(
            btn_frame,
            text="Общая статистика",
            command=self._show_statistics,
            width=18
        ).pack(side="left", padx=5)

        # Область для вывода отчётов
        self.report_text = tk.Text(self.reports_frame, height=25, font=("Consolas", 10))
        self.report_text.pack(fill="both", expand=True, padx=10, pady=10)

        scrollbar = ttk.Scrollbar(self.report_text, command=self.report_text.yview)
        self.report_text.configure(yscrollcommand=scrollbar.set)
        scrollbar.place(relx=1, rely=0, relheight=1, anchor="ne")

    def _update_report_semester_combo(self):
        """Обновление списка семестров для отчётов."""
        semesters = self.db.get_semesters()
        if semesters:
            self.report_semester_combo['values'] = [f"{s['id']}: {s['name']}" for s in semesters]
            self.report_semester_combo.current(0)

    def _generate_report(self):
        """Генерация отчёта по успеваемости."""
        semester_text = self.report_semester_var.get()
        if not semester_text:
            messagebox.showwarning("Внимание", "Выберите семестр!")
            return

        semester_id = int(semester_text.split(":")[0])
        report = self.db.get_semester_report(semester_id)

        self.report_text.delete("1.0", "end")

        self.report_text.insert("end", "=" * 60 + "\n")
        self.report_text.insert("end", "ОТЧЁТ ПО УСПЕВАЕМОСТИ ЗА СЕМЕСТР\n")
        self.report_text.insert("end", "=" * 60 + "\n\n")

        general = report['general']
        self.report_text.insert("end", "ОБЩАЯ СТАТИСТИКА:\n")
        self.report_text.insert("end", "-" * 40 + "\n")
        self.report_text.insert("end", f"Студентов с оценками: {general.get('students_count', 0)}\n")
        self.report_text.insert("end", f"Всего оценок: {general.get('grades_count', 0)}\n")
        self.report_text.insert("end", f"Средний балл: {general.get('avg_grade', 0):.2f}\n\n")

        self.report_text.insert("end", "РАСПРЕДЕЛЕНИЕ ОЦЕНОК:\n")
        self.report_text.insert("end", f"  Отлично (5): {general.get('excellent', 0)}\n")
        self.report_text.insert("end", f"  Хорошо (4): {general.get('good', 0)}\n")
        self.report_text.insert("end", f"  Удовлетворительно (3): {general.get('satisfactory', 0)}\n")
        self.report_text.insert("end", f"  Неудовлетворительно (2): {general.get('poor', 0)}\n\n")

        self.report_text.insert("end", "ПО ГРУППАМ:\n")
        self.report_text.insert("end", "-" * 40 + "\n")
        self.report_text.insert("end", f"{'Группа':<15} {'Студентов':<15} {'Ср. балл':<15}\n")
        self.report_text.insert("end", "-" * 40 + "\n")

        for group in report['groups']:
            self.report_text.insert("end",
                f"{group['group_name']:<15} {group['students_count']:<15} {group['avg_grade']:<15.2f}\n"
            )

    def _show_debtors(self):
        """Показ должников."""
        semester_text = self.report_semester_var.get()
        semester_id = int(semester_text.split(":")[0]) if semester_text else None

        debtors = self.db.get_debtors(semester_id)

        self.report_text.delete("1.0", "end")

        self.report_text.insert("end", "=" * 60 + "\n")
        self.report_text.insert("end", "СПИСОК ДОЛЖНИКОВ (оценки '2')\n")
        self.report_text.insert("end", "=" * 60 + "\n\n")

        if not debtors:
            self.report_text.insert("end", "Должников не найдено!\n")
        else:
            self.report_text.insert("end", f"{'ФИО':<40} {'Группа':<15} {'Долгов':<10}\n")
            self.report_text.insert("end", "-" * 65 + "\n")

            for debtor in debtors:
                full_name = f"{debtor['last_name']} {debtor['first_name']} {debtor['patronymic']}"
                self.report_text.insert("end",
                    f"{full_name:<40} {debtor['group_name']:<15} {debtor['debt_count']:<10}\n"
                )

    def _show_group_avg(self):
        """Показ среднего балла по группам."""
        groups = self.db.get_groups()
        semester_text = self.report_semester_var.get()
        semester_id = int(semester_text.split(":")[0]) if semester_text else None

        self.report_text.delete("1.0", "end")

        self.report_text.insert("end", "=" * 60 + "\n")
        self.report_text.insert("end", "СРЕДНИЙ БАЛЛ ПО ГРУППАМ\n")
        self.report_text.insert("end", "=" * 60 + "\n\n")

        self.report_text.insert("end", f"{'Группа':<20} {'Специальность':<25} {'Ср. балл':<15}\n")
        self.report_text.insert("end", "-" * 60 + "\n")

        for group in groups:
            avg = self.db.get_average_grade_by_group(group['id'], semester_id)
            self.report_text.insert("end",
                f"{group['name']:<20} {group.get('specialty_name', ''):<25} {avg:<15.2f}\n"
            )

    def _show_discipline_avg(self):
        """Показ среднего балла по дисциплинам."""
        disciplines = self.db.get_disciplines()
        semester_text = self.report_semester_var.get()
        semester_id = int(semester_text.split(":")[0]) if semester_text else None

        self.report_text.delete("1.0", "end")

        self.report_text.insert("end", "=" * 60 + "\n")
        self.report_text.insert("end", "СРЕДНИЙ БАЛЛ ПО ДИСЦИПЛИНАМ\n")
        self.report_text.insert("end", "=" * 60 + "\n\n")

        self.report_text.insert("end", f"{'Дисциплина':<40} {'Ср. балл':<15}\n")
        self.report_text.insert("end", "-" * 55 + "\n")

        for disc in disciplines:
            avg = self.db.get_average_grade_by_discipline(disc['id'], semester_id)
            self.report_text.insert("end",
                f"{disc['name']:<40} {avg:<15.2f}\n"
            )

    def _show_statistics(self):
        """Показ общей статистики."""
        stats = self.db.get_statistics()

        self.report_text.delete("1.0", "end")

        self.report_text.insert("end", "=" * 60 + "\n")
        self.report_text.insert("end", "ОБЩАЯ СТАТИСТИКА ПО СИСТЕМЕ\n")
        self.report_text.insert("end", "=" * 60 + "\n\n")

        self.report_text.insert("end", f"Студентов: {stats['students']}\n")
        self.report_text.insert("end", f"Преподавателей: {stats['teachers']}\n")
        self.report_text.insert("end", f"Групп: {stats['groups']}\n")
        self.report_text.insert("end", f"Дисциплин: {stats['disciplines']}\n")
        self.report_text.insert("end", f"Оценок: {stats['grades']}\n")

    # ==================== МЕТОДЫ ЗАПУСКА ====================

    def run(self):
        """Запуск приложения."""
        self.root.mainloop()
        self.db.close()


# ==================== ДИАЛОГОВЫЕ ОКНА ====================

class StudentDialog:
    """Диалог добавления/редактирования студента."""

    def __init__(self, parent, db: Database, is_edit: bool = False, student: dict = None):
        self.db = db
        self.is_edit = is_edit
        self.student = student
        self.result = False

        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Редактирование студента" if is_edit else "Добавление студента")
        self.dialog.geometry("500x500")
        self.dialog.transient(parent)
        self.dialog.grab_set()

        self._create_widgets()

        if is_edit and student:
            self._load_data()

        self.dialog.wait_window()

    def _create_widgets(self):
        """Создание элементов формы."""
        # ФИО
        tk.Label(self.dialog, text="Фамилия:", font=("Arial", 10)).grid(row=0, column=0, padx=10, pady=5, sticky="e")
        self.last_name_var = tk.StringVar()
        tk.Entry(self.dialog, textvariable=self.last_name_var, width=30).grid(row=0, column=1, padx=10, pady=5)

        tk.Label(self.dialog, text="Имя:", font=("Arial", 10)).grid(row=1, column=0, padx=10, pady=5, sticky="e")
        self.first_name_var = tk.StringVar()
        tk.Entry(self.dialog, textvariable=self.first_name_var, width=30).grid(row=1, column=1, padx=10, pady=5)

        tk.Label(self.dialog, text="Отчество:", font=("Arial", 10)).grid(row=2, column=0, padx=10, pady=5, sticky="e")
        self.patronymic_var = tk.StringVar()
        tk.Entry(self.dialog, textvariable=self.patronymic_var, width=30).grid(row=2, column=1, padx=10, pady=5)

        # Дата рождения
        tk.Label(self.dialog, text="Дата рождения (YYYY-MM-DD):", font=("Arial", 10)).grid(
            row=3, column=0, padx=10, pady=5, sticky="e"
        )
        self.birth_date_var = tk.StringVar()
        tk.Entry(self.dialog, textvariable=self.birth_date_var, width=30).grid(row=3, column=1, padx=10, pady=5)

        # Группа
        tk.Label(self.dialog, text="Группа:", font=("Arial", 10)).grid(row=4, column=0, padx=10, pady=5, sticky="e")
        self.group_var = tk.StringVar()
        groups = self.db.get_groups()
        group_combo = ttk.Combobox(
            self.dialog,
            textvariable=self.group_var,
            values=[f"{g['id']}: {g['name']}" for g in groups],
            width=27,
            state="readonly"
        )
        group_combo.grid(row=4, column=1, padx=10, pady=5)

        # Контакты
        tk.Label(self.dialog, text="Телефон:", font=("Arial", 10)).grid(row=5, column=0, padx=10, pady=5, sticky="e")
        self.phone_var = tk.StringVar()
        tk.Entry(self.dialog, textvariable=self.phone_var, width=30).grid(row=5, column=1, padx=10, pady=5)

        tk.Label(self.dialog, text="Email:", font=("Arial", 10)).grid(row=6, column=0, padx=10, pady=5, sticky="e")
        self.email_var = tk.StringVar()
        tk.Entry(self.dialog, textvariable=self.email_var, width=30).grid(row=6, column=1, padx=10, pady=5)

        # Кнопки
        btn_frame = tk.Frame(self.dialog)
        btn_frame.grid(row=7, column=0, columnspan=2, pady=20)

        tk.Button(
            btn_frame,
            text="Сохранить",
            command=self._save,
            width=15,
            bg="#4CAF50",
            fg="white"
        ).pack(side="left", padx=10)

        tk.Button(
            btn_frame,
            text="Отмена",
            command=self.dialog.destroy,
            width=15
        ).pack(side="left", padx=10)

    def _load_data(self):
        """Загрузка данных для редактирования."""
        self.last_name_var.set(self.student['last_name'])
        self.first_name_var.set(self.student['first_name'])
        self.patronymic_var.set(self.student.get('patronymic', ''))
        self.birth_date_var.set(self.student.get('birth_date', ''))
        self.phone_var.set(self.student.get('phone', ''))
        self.email_var.set(self.student.get('email', ''))
        self.group_var.set(f"{self.student['group_id']}: {self.student.get('group_name', '')}")

    def _save(self):
        """Сохранение данных."""
        # Валидация
        last_name = self.last_name_var.get().strip()
        first_name = self.first_name_var.get().strip()
        patronymic = self.patronymic_var.get().strip()

        if not last_name or not first_name:
            messagebox.showerror("Ошибка", "ФИО не может быть пустым!")
            return

        # Парсинг группы
        group_text = self.group_var.get()
        if not group_text:
            messagebox.showerror("Ошибка", "Выберите группу!")
            return
        group_id = int(group_text.split(":")[0])

        # Проверка дубликатов
        if not self.is_edit:
            if self.db.check_student_exists(last_name, first_name, patronymic, group_id):
                messagebox.showerror("Ошибка", "Студент с такими данными уже существует в этой группе!")
                return

        try:
            if self.is_edit:
                self.db.update_student(
                    self.student['id'],
                    last_name, first_name, patronymic,
                    self.birth_date_var.get(), group_id,
                    self.phone_var.get(), self.email_var.get()
                )
            else:
                self.db.add_student(
                    last_name, first_name, patronymic,
                    self.birth_date_var.get(), group_id,
                    self.phone_var.get(), self.email_var.get()
                )
            self.result = True
            self.dialog.destroy()
            messagebox.showinfo("Успех", "Данные сохранены!")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось сохранить данные: {e}")


class TeacherDialog:
    """Диалог добавления/редактирования преподавателя."""

    def __init__(self, parent, db: Database, is_edit: bool = False, teacher: dict = None):
        self.db = db
        self.is_edit = is_edit
        self.teacher = teacher
        self.result = False

        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Редактирование преподавателя" if is_edit else "Добавление преподавателя")
        self.dialog.geometry("500x400")
        self.dialog.transient(parent)
        self.dialog.grab_set()

        self._create_widgets()

        if is_edit and teacher:
            self._load_data()

        self.dialog.wait_window()

    def _create_widgets(self):
        """Создание элементов формы."""
        tk.Label(self.dialog, text="Фамилия:", font=("Arial", 10)).grid(row=0, column=0, padx=10, pady=5, sticky="e")
        self.last_name_var = tk.StringVar()
        tk.Entry(self.dialog, textvariable=self.last_name_var, width=30).grid(row=0, column=1, padx=10, pady=5)

        tk.Label(self.dialog, text="Имя:", font=("Arial", 10)).grid(row=1, column=0, padx=10, pady=5, sticky="e")
        self.first_name_var = tk.StringVar()
        tk.Entry(self.dialog, textvariable=self.first_name_var, width=30).grid(row=1, column=1, padx=10, pady=5)

        tk.Label(self.dialog, text="Отчество:", font=("Arial", 10)).grid(row=2, column=0, padx=10, pady=5, sticky="e")
        self.patronymic_var = tk.StringVar()
        tk.Entry(self.dialog, textvariable=self.patronymic_var, width=30).grid(row=2, column=1, padx=10, pady=5)

        tk.Label(self.dialog, text="Должность:", font=("Arial", 10)).grid(row=3, column=0, padx=10, pady=5, sticky="e")
        self.position_var = tk.StringVar()
        tk.Entry(self.dialog, textvariable=self.position_var, width=30).grid(row=3, column=1, padx=10, pady=5)

        tk.Label(self.dialog, text="Телефон:", font=("Arial", 10)).grid(row=4, column=0, padx=10, pady=5, sticky="e")
        self.phone_var = tk.StringVar()
        tk.Entry(self.dialog, textvariable=self.phone_var, width=30).grid(row=4, column=1, padx=10, pady=5)

        tk.Label(self.dialog, text="Email:", font=("Arial", 10)).grid(row=5, column=0, padx=10, pady=5, sticky="e")
        self.email_var = tk.StringVar()
        tk.Entry(self.dialog, textvariable=self.email_var, width=30).grid(row=5, column=1, padx=10, pady=5)

        btn_frame = tk.Frame(self.dialog)
        btn_frame.grid(row=6, column=0, columnspan=2, pady=20)

        tk.Button(btn_frame, text="Сохранить", command=self._save, width=15, bg="#4CAF50", fg="white").pack(side="left", padx=10)
        tk.Button(btn_frame, text="Отмена", command=self.dialog.destroy, width=15).pack(side="left", padx=10)

    def _load_data(self):
        self.last_name_var.set(self.teacher['last_name'])
        self.first_name_var.set(self.teacher['first_name'])
        self.patronymic_var.set(self.teacher.get('patronymic', ''))
        self.position_var.set(self.teacher.get('position', ''))
        self.phone_var.set(self.teacher.get('phone', ''))
        self.email_var.set(self.teacher.get('email', ''))

    def _save(self):
        last_name = self.last_name_var.get().strip()
        first_name = self.first_name_var.get().strip()

        if not last_name or not first_name:
            messagebox.showerror("Ошибка", "ФИО не может быть пустым!")
            return

        try:
            if self.is_edit:
                self.db.update_teacher(
                    self.teacher['id'], last_name, first_name,
                    self.patronymic_var.get(), self.position_var.get(),
                    self.phone_var.get(), self.email_var.get()
                )
            else:
                self.db.add_teacher(
                    last_name, first_name, self.patronymic_var.get(),
                    self.position_var.get(), self.phone_var.get(), self.email_var.get()
                )
            self.result = True
            self.dialog.destroy()
            messagebox.showinfo("Успех", "Данные сохранены!")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось сохранить данные: {e}")


class DisciplineDialog:
    """Диалог добавления/редактирования дисциплины."""

    def __init__(self, parent, db: Database, is_edit: bool = False, discipline: dict = None):
        self.db = db
        self.is_edit = is_edit
        self.discipline = discipline
        self.result = False

        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Редактирование дисциплины" if is_edit else "Добавление дисциплины")
        self.dialog.geometry("400x300")
        self.dialog.transient(parent)
        self.dialog.grab_set()

        self._create_widgets()

        if is_edit and discipline:
            self._load_data()

        self.dialog.wait_window()

    def _create_widgets(self):
        tk.Label(self.dialog, text="Название:", font=("Arial", 10)).grid(row=0, column=0, padx=10, pady=10, sticky="e")
        self.name_var = tk.StringVar()
        tk.Entry(self.dialog, textvariable=self.name_var, width=30).grid(row=0, column=1, padx=10, pady=10)

        tk.Label(self.dialog, text="Код:", font=("Arial", 10)).grid(row=1, column=0, padx=10, pady=10, sticky="e")
        self.code_var = tk.StringVar()
        tk.Entry(self.dialog, textvariable=self.code_var, width=30).grid(row=1, column=1, padx=10, pady=10)

        tk.Label(self.dialog, text="Зачётные единицы:", font=("Arial", 10)).grid(row=2, column=0, padx=10, pady=10, sticky="e")
        self.credits_var = tk.StringVar()
        tk.Entry(self.dialog, textvariable=self.credits_var, width=30).grid(row=2, column=1, padx=10, pady=10)

        btn_frame = tk.Frame(self.dialog)
        btn_frame.grid(row=3, column=0, columnspan=2, pady=20)

        tk.Button(btn_frame, text="Сохранить", command=self._save, width=15, bg="#4CAF50", fg="white").pack(side="left", padx=10)
        tk.Button(btn_frame, text="Отмена", command=self.dialog.destroy, width=15).pack(side="left", padx=10)

    def _load_data(self):
        self.name_var.set(self.discipline['name'])
        self.code_var.set(self.discipline.get('code', ''))
        self.credits_var.set(self.discipline.get('credits', ''))

    def _save(self):
        name = self.name_var.get().strip()
        if not name:
            messagebox.showerror("Ошибка", "Название дисциплины не может быть пустым!")
            return

        try:
            credits_val = int(self.credits_var.get()) if self.credits_var.get() else None
            if self.is_edit:
                self.db.update_discipline(
                    self.discipline['id'], name,
                    self.code_var.get(), credits_val
                )
            else:
                self.db.add_discipline(name, self.code_var.get(), credits_val)
            self.result = True
            self.dialog.destroy()
            messagebox.showinfo("Успех", "Данные сохранены!")
        except ValueError:
            messagebox.showerror("Ошибка", "Зачётные единицы должны быть числом!")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось сохранить данные: {e}")


class GradeDialog:
    """Диалог добавления/редактирования оценки."""

    def __init__(self, parent, db: Database, is_edit: bool = False, grade: dict = None):
        self.db = db
        self.is_edit = is_edit
        self.grade = grade
        self.result = False

        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Редактирование оценки" if is_edit else "Выставление оценки")
        self.dialog.geometry("550x450")
        self.dialog.transient(parent)
        self.dialog.grab_set()

        self._create_widgets()

        if is_edit and grade:
            self._load_data()

        self.dialog.wait_window()

    def _load_data(self):
        """Загрузка данных для редактирования."""
        # Студент
        students = self.db.get_students()
        student_names = [f"{s['id']}: {s['last_name']} {s['first_name']} {s['patronymic']}" for s in students]
        if self.grade.get('student_name'):
            for i, name in enumerate(student_names):
                if self.grade['student_name'] in name:
                    self.student_var.set(name)
                    break

        # Дисциплина
        disciplines = self.db.get_disciplines()
        disc_names = [f"{d['id']}: {d['name']}" for d in disciplines]
        if self.grade.get('discipline_name'):
            for i, name in enumerate(disc_names):
                if self.grade['discipline_name'] in name:
                    self.discipline_var.set(name)
                    break

        # Семестр
        semesters = self.db.get_semesters()
        sem_names = [f"{s['id']}: {s['name']}" for s in semesters]
        if self.grade.get('semester_name'):
            for i, name in enumerate(sem_names):
                if self.grade['semester_name'] in name:
                    self.semester_var.set(name)
                    break

        # Тип оценки
        self.grade_type_var.set(self.grade.get('grade_type', 'exam'))
        self._update_grade_hint()

        # Оценка
        grade_val = self.grade.get('grade')
        if self.grade.get('grade_type') == 'zachet':
            self.grade_var.set("Зачтено" if grade_val == 5 else "Не зачтено")
        else:
            self.grade_var.set(str(grade_val) if grade_val else "")

        # Дата и комментарий
        self.date_var.set(self.grade.get('date_eval', ''))
        self.comment_var.set(self.grade.get('comment', ''))

    def _create_widgets(self):
        # Студент
        tk.Label(self.dialog, text="Студент:", font=("Arial", 10)).grid(row=0, column=0, padx=10, pady=10, sticky="e")
        students = self.db.get_students()
        self.student_var = tk.StringVar()
        student_combo = ttk.Combobox(
            self.dialog,
            textvariable=self.student_var,
            values=[f"{s['id']}: {s['last_name']} {s['first_name']} {s['patronymic']}" for s in students],
            width=45,
            state="readonly"
        )
        student_combo.grid(row=0, column=1, padx=10, pady=10)

        # Дисциплина
        tk.Label(self.dialog, text="Дисциплина:", font=("Arial", 10)).grid(row=1, column=0, padx=10, pady=10, sticky="e")
        disciplines = self.db.get_disciplines()
        self.discipline_var = tk.StringVar()
        disc_combo = ttk.Combobox(
            self.dialog,
            textvariable=self.discipline_var,
            values=[f"{d['id']}: {d['name']}" for d in disciplines],
            width=45,
            state="readonly"
        )
        disc_combo.grid(row=1, column=1, padx=10, pady=10)

        # Семестр
        tk.Label(self.dialog, text="Семестр:", font=("Arial", 10)).grid(row=2, column=0, padx=10, pady=10, sticky="e")
        semesters = self.db.get_semesters()
        self.semester_var = tk.StringVar()
        sem_combo = ttk.Combobox(
            self.dialog,
            textvariable=self.semester_var,
            values=[f"{s['id']}: {s['name']}" for s in semesters],
            width=45,
            state="readonly"
        )
        sem_combo.grid(row=2, column=1, padx=10, pady=10)

        # Тип оценки
        tk.Label(self.dialog, text="Тип оценки:", font=("Arial", 10)).grid(row=3, column=0, padx=10, pady=10, sticky="e")
        self.grade_type_var = tk.StringVar(value="exam")
        type_frame = tk.Frame(self.dialog)
        type_frame.grid(row=3, column=1, padx=10, pady=10)
        tk.Radiobutton(type_frame, text="Экзамен", variable=self.grade_type_var, value="exam").pack(side="left")
        tk.Radiobutton(type_frame, text="Зачет", variable=self.grade_type_var, value="zachet").pack(side="left")

        # Оценка (зависит от типа)
        tk.Label(self.dialog, text="Оценка:", font=("Arial", 10)).grid(row=4, column=0, padx=10, pady=10, sticky="e")
        self.grade_var = tk.StringVar()
        self.grade_entry = tk.Entry(self.dialog, textvariable=self.grade_var, width=30)
        self.grade_entry.grid(row=4, column=1, padx=10, pady=10)
        
        # Подсказка для оценки
        self.grade_hint_label = tk.Label(self.dialog, text="Оценка от 2 до 5", font=("Arial", 9), fg="gray")
        self.grade_hint_label.grid(row=5, column=1, padx=10, pady=0, sticky="w")
        
        # Обработчик изменения типа оценки
        self.grade_type_var.trace('w', self._update_grade_hint)

        # Дата
        tk.Label(self.dialog, text="Дата (YYYY-MM-DD):", font=("Arial", 10)).grid(row=6, column=0, padx=10, pady=10, sticky="e")
        self.date_var = tk.StringVar(value=datetime.now().strftime("%Y-%m-%d"))
        tk.Entry(self.dialog, textvariable=self.date_var, width=30).grid(row=6, column=1, padx=10, pady=10)

        # Комментарий
        tk.Label(self.dialog, text="Комментарий:", font=("Arial", 10)).grid(row=7, column=0, padx=10, pady=10, sticky="ne")
        self.comment_var = tk.StringVar()
        tk.Entry(self.dialog, textvariable=self.comment_var, width=45).grid(row=7, column=1, padx=10, pady=10)

        # Кнопки
        btn_frame = tk.Frame(self.dialog)
        btn_frame.grid(row=8, column=0, columnspan=2, pady=20)

        tk.Button(btn_frame, text="Сохранить", command=self._save, width=15, bg="#4CAF50", fg="white").pack(side="left", padx=10)
        tk.Button(btn_frame, text="Отмена", command=self.dialog.destroy, width=15).pack(side="left", padx=10)

    def _update_grade_hint(self, *args):
        """Обновление подсказки для оценки."""
        if self.grade_type_var.get() == "exam":
            self.grade_hint_label.config(text="Оценка от 2 до 5")
        else:
            self.grade_hint_label.config(text="Зачтено / Не зачтено")

    def _save(self):
        # Валидация
        student_text = self.student_var.get()
        discipline_text = self.discipline_var.get()
        semester_text = self.semester_var.get()

        if not student_text or not discipline_text or not semester_text:
            messagebox.showerror("Ошибка", "Заполните все поля!")
            return

        student_id = int(student_text.split(":")[0])
        discipline_id = int(discipline_text.split(":")[0])
        semester_id = int(semester_text.split(":")[0])
        grade_type = self.grade_type_var.get()

        grade_input = self.grade_var.get().strip().lower()
        
        # Валидация оценки в зависимости от типа
        if grade_type == 'exam':
            try:
                grade = int(grade_input)
                if grade < 2 or grade > 5:
                    messagebox.showerror("Ошибка", "Оценка должна быть от 2 до 5!")
                    return
                grade_str = str(grade)
            except ValueError:
                messagebox.showerror("Ошибка", "Оценка должна быть числом!")
                return
        else:
            # Зачет
            if grade_input in ['зачтено', 'з', 'зачет', '5']:
                grade_str = 'зачтено'
            elif grade_input in ['не зачтено', 'н', 'незачтено', '2']:
                grade_str = 'не зачтено'
            else:
                messagebox.showerror("Ошибка", "Введите 'Зачтено' или 'Не зачтено'!")
                return

        try:
            if self.is_edit:
                self.db.update_grade(
                    self.grade['id'],
                    student_id, discipline_id, semester_id,
                    grade_type, grade_str, self.date_var.get(), self.comment_var.get()
                )
            else:
                self.db.add_grade(
                    student_id, discipline_id, semester_id,
                    grade_type, grade_str, self.date_var.get(), self.comment_var.get()
                )
            self.result = True
            self.dialog.destroy()
            messagebox.showinfo("Успех", "Данные сохранены!")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось сохранить данные: {e}")
