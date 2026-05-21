"""
Модуль работы с базой данных SQLite для системы учёта успеваемости студентов.
Предназначен для курсовой работы по теме: «Проектирование базы данных „Успеваемость студентов в ВУЗе"».
"""

import sqlite3
import os
import shutil
from datetime import datetime
from typing import Optional, List, Tuple, Any


class Database:
    """Класс для работы с базой данных SQLite."""

    def __init__(self, db_path: str = "university.db"):
        """
        Инициализация подключения к базе данных.

        Args:
            db_path: Путь к файлу базы данных.
        """
        self.db_path = db_path
        self.connection: Optional[sqlite3.Connection] = None
        self.cursor: Optional[sqlite3.Cursor] = None
        self._connect()
        self._create_tables()
        self._init_users()
        self._init_sample_data()

    def _connect(self) -> None:
        """Установление подключения к базе данных."""
        try:
            self.connection = sqlite3.connect(self.db_path)
            self.connection.row_factory = sqlite3.Row
            self.cursor = self.connection.cursor()
        except sqlite3.Error as e:
            raise ConnectionError(f"Ошибка подключения к БД: {e}")

    def _create_tables(self) -> None:
        """Создание таблиц базы данных при первом запуске."""
        # Таблица пользователей (авторизация)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                role TEXT NOT NULL CHECK(role IN ('admin', 'teacher', 'guest'))
            )
        """)

        # Таблица факультетов
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS faculties (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                dean TEXT
            )
        """)

        # Таблица специальностей
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS specialties (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                faculty_id INTEGER NOT NULL,
                code TEXT NOT NULL,
                name TEXT NOT NULL,
                FOREIGN KEY (faculty_id) REFERENCES faculties(id) ON DELETE CASCADE,
                UNIQUE(faculty_id, code)
            )
        """)

        # Таблица групп
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS groups (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                specialty_id INTEGER NOT NULL,
                year INTEGER NOT NULL,
                FOREIGN KEY (specialty_id) REFERENCES specialties(id) ON DELETE CASCADE,
                UNIQUE(name, year)
            )
        """)

        # Таблица семестров
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS semesters (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                year_start INTEGER NOT NULL,
                year_end INTEGER,
                start_date DATE,
                end_date DATE,
                UNIQUE(name, year_start)
            )
        """)

        # Таблица преподавателей
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS teachers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                last_name TEXT NOT NULL,
                first_name TEXT NOT NULL,
                patronymic TEXT,
                position TEXT,
                phone TEXT,
                email TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(last_name, first_name, patronymic)
            )
        """)

        # Таблица студентов
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                last_name TEXT NOT NULL,
                first_name TEXT NOT NULL,
                patronymic TEXT,
                birth_date DATE,
                group_id INTEGER NOT NULL,
                phone TEXT,
                email TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (group_id) REFERENCES groups(id) ON DELETE CASCADE,
                UNIQUE(last_name, first_name, patronymic, group_id)
            )
        """)

        # Таблица дисциплин
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS disciplines (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                code TEXT,
                credits INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(name)
            )
        """)

        # Таблица связей дисциплин и преподавателей
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS discipline_teachers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                discipline_id INTEGER NOT NULL,
                teacher_id INTEGER NOT NULL,
                FOREIGN KEY (discipline_id) REFERENCES disciplines(id) ON DELETE CASCADE,
                FOREIGN KEY (teacher_id) REFERENCES teachers(id) ON DELETE CASCADE,
                UNIQUE(discipline_id, teacher_id)
            )
        """)

        # Таблица оценок
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS grades (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                discipline_id INTEGER NOT NULL,
                semester_id INTEGER NOT NULL,
                grade_type TEXT NOT NULL CHECK(grade_type IN ('exam', 'zachet')),
                grade INTEGER,
                date_eval DATE NOT NULL,
                comment TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
                FOREIGN KEY (discipline_id) REFERENCES disciplines(id) ON DELETE CASCADE,
                FOREIGN KEY (semester_id) REFERENCES semesters(id) ON DELETE CASCADE
            )
        """)

        # Индексы для ускорения поиска
        self.cursor.execute("CREATE INDEX IF NOT EXISTS idx_students_group ON students(group_id)")
        self.cursor.execute("CREATE INDEX IF NOT EXISTS idx_students_name ON students(last_name, first_name)")
        self.cursor.execute("CREATE INDEX IF NOT EXISTS idx_grades_student ON grades(student_id)")
        self.cursor.execute("CREATE INDEX IF NOT EXISTS idx_grades_discipline ON grades(discipline_id)")
        self.cursor.execute("CREATE INDEX IF NOT EXISTS idx_grades_semester ON grades(semester_id)")

        self.connection.commit()

    def _init_users(self) -> None:
        """Инициализация пользователей системы."""
        default_users = [
            ('admin', 'admin123', 'admin'),
            ('teacher', 'teacher123', 'teacher'),
            ('guest', 'guest123', 'guest'),
        ]
        for username, password, role in default_users:
            try:
                self.cursor.execute(
                    "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
                    (username, password, role)
                )
            except sqlite3.IntegrityError:
                pass  # Пользователь уже существует
        self.connection.commit()

    def _init_sample_data(self) -> None:
        """Инициализация тестовыми данными."""
        # Добавляем семестры
        semesters = [
            ('1 семестр 2024-2025', 2024, 2025, '2024-09-01', '2025-01-25'),
            ('2 семестр 2024-2025', 2024, 2025, '2025-02-01', '2025-06-30'),
            ('1 семестр 2023-2024', 2023, 2024, '2023-09-01', '2024-01-25'),
        ]
        for name, year_start, year_end, start_date, end_date in semesters:
            try:
                self.cursor.execute(
                    "INSERT INTO semesters (name, year_start, year_end, start_date, end_date) VALUES (?, ?, ?, ?, ?)",
                    (name, year_start, year_end, start_date, end_date)
                )
            except sqlite3.IntegrityError:
                pass

        # Добавляем факультеты
        faculties = [
            ('Информационных технологий', 'Иванов И.И.'),
            ('Экономический', 'Петров П.П.'),
            ('Юридический', 'Сидоров С.С.'),
        ]
        for name, dean in faculties:
            try:
                self.cursor.execute(
                    "INSERT INTO faculties (name, dean) VALUES (?, ?)",
                    (name, dean)
                )
            except sqlite3.IntegrityError:
                pass

        self.connection.commit()

    # ==================== МЕТОДЫ АВТОРИЗАЦИИ ====================

    def authenticate(self, username: str, password: str) -> Optional[Tuple[int, str]]:
        """
        Проверка данных пользователя для авторизации.

        Args:
            username: Имя пользователя.
            password: Пароль.

        Returns:
            Кортеж (id, role) при успешной авторизации, иначе None.
        """
        self.cursor.execute(
            "SELECT id, role FROM users WHERE username = ? AND password = ?",
            (username, password)
        )
        result = self.cursor.fetchone()
        if result:
            return result['id'], result['role']
        return None

    # ==================== МЕТОДЫ ДЛЯ СТУДЕНТОВ ====================

    def add_student(self, last_name: str, first_name: str, patronymic: str,
                    birth_date: str, group_id: int, phone: str = None,
                    email: str = None) -> int:
        """
        Добавление нового студента.

        Args:
            last_name: Фамилия.
            first_name: Имя.
            patronymic: Отчество.
            birth_date: Дата рождения (YYYY-MM-DD).
            group_id: ID группы.
            phone: Телефон.
            email: Email.

        Returns:
            ID созданного студента.

        Raises:
            sqlite3.IntegrityError: Если студент с такими данными уже существует.
        """
        self.cursor.execute(
            """INSERT INTO students (last_name, first_name, patronymic, birth_date, group_id, phone, email)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (last_name, first_name, patronymic, birth_date, group_id, phone, email)
        )
        self.connection.commit()
        return self.cursor.lastrowid

    def update_student(self, student_id: int, last_name: str, first_name: str,
                       patronymic: str, birth_date: str, group_id: int,
                       phone: str = None, email: str = None) -> bool:
        """Обновление данных студента."""
        self.cursor.execute(
            """UPDATE students SET last_name=?, first_name=?, patronymic=?,
               birth_date=?, group_id=?, phone=?, email=? WHERE id=?""",
            (last_name, first_name, patronymic, birth_date, group_id, phone, email, student_id)
        )
        self.connection.commit()
        return self.cursor.rowcount > 0

    def delete_student(self, student_id: int) -> bool:
        """Удаление студента."""
        self.cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
        self.connection.commit()
        return self.cursor.rowcount > 0

    def get_student(self, student_id: int) -> Optional[dict]:
        """Получение данных студента по ID."""
        self.cursor.execute("""
            SELECT s.*, g.name as group_name, sp.name as specialty_name, f.name as faculty_name
            FROM students s
            LEFT JOIN groups g ON s.group_id = g.id
            LEFT JOIN specialties sp ON g.specialty_id = sp.id
            LEFT JOIN faculties f ON sp.faculty_id = f.id
            WHERE s.id = ?
        """, (student_id,))
        result = self.cursor.fetchone()
        return dict(result) if result else None

    def get_students(self, search: str = None, group_id: int = None,
                     faculty_id: int = None) -> List[dict]:
        """
        Получение списка студентов с фильтрацией.

        Args:
            search: Поиск по ФИО.
            group_id: Фильтр по группе.
            faculty_id: Фильтр по факультету.

        Returns:
            Список студентов.
        """
        query = """
            SELECT s.*, g.name as group_name, sp.name as specialty_name, f.name as faculty_name
            FROM students s
            LEFT JOIN groups g ON s.group_id = g.id
            LEFT JOIN specialties sp ON g.specialty_id = sp.id
            LEFT JOIN faculties f ON sp.faculty_id = f.id
            WHERE 1=1
        """
        params = []

        if search:
            query += " AND (s.last_name LIKE ? OR s.first_name LIKE ? OR s.patronymic LIKE ?)"
            params.extend([f"%{search}%", f"%{search}%", f"%{search}%"])

        if group_id:
            query += " AND s.group_id = ?"
            params.append(group_id)

        if faculty_id:
            query += " AND f.id = ?"
            params.append(faculty_id)

        query += " ORDER BY s.last_name, s.first_name"

        self.cursor.execute(query, params)
        return [dict(row) for row in self.cursor.fetchall()]

    def check_student_exists(self, last_name: str, first_name: str,
                             patronymic: str, group_id: int) -> bool:
        """Проверка существования студента (защита от дублирования)."""
        self.cursor.execute(
            """SELECT COUNT(*) FROM students
               WHERE last_name = ? AND first_name = ? AND patronymic = ? AND group_id = ?""",
            (last_name, first_name, patronymic, group_id)
        )
        return self.cursor.fetchone()[0] > 0

    # ==================== МЕТОДЫ ДЛЯ ПРЕПОДАВАТЕЛЕЙ ====================

    def add_teacher(self, last_name: str, first_name: str, patronymic: str,
                    position: str = None, phone: str = None,
                    email: str = None) -> int:
        """Добавление преподавателя."""
        self.cursor.execute(
            """INSERT INTO teachers (last_name, first_name, patronymic, position, phone, email)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (last_name, first_name, patronymic, position, phone, email)
        )
        self.connection.commit()
        return self.cursor.lastrowid

    def update_teacher(self, teacher_id: int, last_name: str, first_name: str,
                       patronymic: str, position: str = None,
                       phone: str = None, email: str = None) -> bool:
        """Обновление данных преподавателя."""
        self.cursor.execute(
            """UPDATE teachers SET last_name=?, first_name=?, patronymic=?,
               position=?, phone=?, email=? WHERE id=?""",
            (last_name, first_name, patronymic, position, phone, email, teacher_id)
        )
        self.connection.commit()
        return self.cursor.rowcount > 0

    def delete_teacher(self, teacher_id: int) -> bool:
        """Удаление преподавателя."""
        self.cursor.execute("DELETE FROM teachers WHERE id = ?", (teacher_id,))
        self.connection.commit()
        return self.cursor.rowcount > 0

    def get_teacher(self, teacher_id: int) -> Optional[dict]:
        """Получение данных преподавателя по ID."""
        self.cursor.execute("SELECT * FROM teachers WHERE id = ?", (teacher_id,))
        result = self.cursor.fetchone()
        return dict(result) if result else None

    def get_teachers(self, search: str = None) -> List[dict]:
        """Получение списка преподавателей."""
        query = "SELECT * FROM teachers WHERE 1=1"
        params = []

        if search:
            query += " AND (last_name LIKE ? OR first_name LIKE ? OR patronymic LIKE ?)"
            params.extend([f"%{search}%", f"%{search}%", f"%{search}%"])

        query += " ORDER BY last_name, first_name"

        self.cursor.execute(query, params)
        return [dict(row) for row in self.cursor.fetchall()]

    # ==================== МЕТОДЫ ДЛЯ ДИСЦИПЛИН ====================

    def add_discipline(self, name: str, code: str = None, credits: int = None) -> int:
        """Добавление дисциплины."""
        self.cursor.execute(
            "INSERT INTO disciplines (name, code, credits) VALUES (?, ?, ?)",
            (name, code, credits)
        )
        self.connection.commit()
        return self.cursor.lastrowid

    def update_discipline(self, discipline_id: int, name: str, code: str = None,
                          credits: int = None) -> bool:
        """Обновление дисциплины."""
        self.cursor.execute(
            "UPDATE disciplines SET name=?, code=?, credits=? WHERE id=?",
            (name, code, credits, discipline_id)
        )
        self.connection.commit()
        return self.cursor.rowcount > 0

    def delete_discipline(self, discipline_id: int) -> bool:
        """Удаление дисциплины."""
        self.cursor.execute("DELETE FROM disciplines WHERE id = ?", (discipline_id,))
        self.connection.commit()
        return self.cursor.rowcount > 0

    def get_discipline(self, discipline_id: int) -> Optional[dict]:
        """Получение дисциплины по ID."""
        self.cursor.execute("SELECT * FROM disciplines WHERE id = ?", (discipline_id,))
        result = self.cursor.fetchone()
        return dict(result) if result else None

    def get_disciplines(self, search: str = None) -> List[dict]:
        """Получение списка дисциплин."""
        query = "SELECT * FROM disciplines WHERE 1=1"
        params = []

        if search:
            query += " AND name LIKE ?"
            params.append(f"%{search}%")

        query += " ORDER BY name"

        self.cursor.execute(query, params)
        return [dict(row) for row in self.cursor.fetchall()]

    # ==================== МЕТОДЫ ДЛЯ ГРУПП И СЕМЕСТРОВ ====================

    def add_group(self, name: str, specialty_id: int, year: int) -> int:
        """Добавление группы."""
        self.cursor.execute(
            "INSERT INTO groups (name, specialty_id, year) VALUES (?, ?, ?)",
            (name, specialty_id, year)
        )
        self.connection.commit()
        return self.cursor.lastrowid

    def get_groups(self) -> List[dict]:
        """Получение списка групп."""
        self.cursor.execute("""
            SELECT g.*, sp.name as specialty_name, f.name as faculty_name
            FROM groups g
            LEFT JOIN specialties sp ON g.specialty_id = sp.id
            LEFT JOIN faculties f ON sp.faculty_id = f.id
            ORDER BY g.name
        """)
        return [dict(row) for row in self.cursor.fetchall()]

    def get_semesters(self) -> List[dict]:
        """Получение списка семестров."""
        self.cursor.execute("SELECT * FROM semesters ORDER BY year_start DESC, name")
        return [dict(row) for row in self.cursor.fetchall()]

    def get_current_semester(self) -> Optional[dict]:
        """Получение текущего семестра."""
        today = datetime.now().date().isoformat()
        self.cursor.execute("""
            SELECT * FROM semesters
            WHERE start_date <= ? AND end_date >= ?
            ORDER BY year_start DESC
            LIMIT 1
        """, (today, today))
        result = self.cursor.fetchone()
        return dict(result) if result else None

    # ==================== МЕТОДЫ ДЛЯ ОЦЕНОК ====================

    def add_grade(self, student_id: int, discipline_id: int, semester_id: int,
                  grade_type: str, grade: str, date_eval: str, comment: str = None) -> int:
        """Выставление оценки."""
        if grade_type == 'exam':
            grade_int = int(grade)
        else:
            # Зачет: зачтено = 5, не зачтено = 2
            grade_int = 5 if grade.lower() in ['зачтено', 'з', 'зачет'] else 2
        
        self.cursor.execute(
            """INSERT INTO grades (student_id, discipline_id, semester_id, grade_type, grade, date_eval, comment)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (student_id, discipline_id, semester_id, grade_type, grade_int, date_eval, comment)
        )
        self.connection.commit()
        return self.cursor.lastrowid

    def update_grade(self, grade_id: int, grade: int, comment: str = None) -> bool:
        """Обновление оценки."""
        self.cursor.execute(
            "UPDATE grades SET grade=?, comment=? WHERE id=?",
            (grade, comment, grade_id)
        )
        self.connection.commit()
        return self.cursor.rowcount > 0

    def delete_grade(self, grade_id: int) -> bool:
        """Удаление оценки."""
        self.cursor.execute("DELETE FROM grades WHERE id = ?", (grade_id,))
        self.connection.commit()
        return self.cursor.rowcount > 0

    def get_grades(self, student_id: int = None, discipline_id: int = None,
                   semester_id: int = None) -> List[dict]:
        """Получение оценок с фильтрацией."""
        query = """
            SELECT g.*,
                   s.last_name || ' ' || s.first_name as student_name,
                   d.name as discipline_name,
                   sem.name as semester_name,
                   CASE g.grade_type
                       WHEN 'exam' THEN 'Экзамен'
                       WHEN 'zachet' THEN 'Зачет'
                   END as grade_type_text,
                   CASE g.grade_type
                       WHEN 'exam' THEN CAST(g.grade AS TEXT)
                       WHEN 'zachet' THEN CASE g.grade
                           WHEN 5 THEN 'Зачтено'
                           WHEN 2 THEN 'Не зачтено'
                       END
                   END as grade_text
            FROM grades g
            LEFT JOIN students s ON g.student_id = s.id
            LEFT JOIN disciplines d ON g.discipline_id = d.id
            LEFT JOIN semesters sem ON g.semester_id = sem.id
            WHERE 1=1
        """
        params = []

        if student_id:
            query += " AND g.student_id = ?"
            params.append(student_id)

        if discipline_id:
            query += " AND g.discipline_id = ?"
            params.append(discipline_id)

        if semester_id:
            query += " AND g.semester_id = ?"
            params.append(semester_id)

        query += " ORDER BY g.date_eval DESC"

        self.cursor.execute(query, params)
        return [dict(row) for row in self.cursor.fetchall()]

    # ==================== ЗАПРОСЫ ДЛЯ ОТЧЁТОВ ====================

    def get_student_grades(self, student_id: int) -> List[dict]:
        """Получение всех оценок студента."""
        self.cursor.execute("""
            SELECT g.*, d.name as discipline_name, sem.name as semester_name,
                   CASE g.grade_type
                       WHEN 'exam' THEN 'Экзамен'
                       WHEN 'zachet' THEN 'Зачет'
                   END as grade_type_text
            FROM grades g
            JOIN disciplines d ON g.discipline_id = d.id
            JOIN semesters sem ON g.semester_id = sem.id
            WHERE g.student_id = ?
            ORDER BY sem.year_start DESC, g.date_eval
        """, (student_id,))
        return [dict(row) for row in self.cursor.fetchall()]

    def get_grades_by_type(self, grade_type: str) -> List[dict]:
        """Получение оценок по типу (exam/zachet)."""
        query = """
            SELECT g.*,
                   s.last_name || ' ' || s.first_name as student_name,
                   d.name as discipline_name,
                   sem.name as semester_name,
                   CASE g.grade
                       WHEN 5 THEN 'Зачтено'
                       WHEN 2 THEN 'Не зачтено'
                       ELSE CAST(g.grade AS TEXT)
                   END as grade_text
            FROM grades g
            LEFT JOIN students s ON g.student_id = s.id
            LEFT JOIN disciplines d ON g.discipline_id = d.id
            LEFT JOIN semesters sem ON g.semester_id = sem.id
            WHERE g.grade_type = ?
            ORDER BY g.date_eval DESC
        """
        self.cursor.execute(query, (grade_type,))
        return [dict(row) for row in self.cursor.fetchall()]

    def get_grade(self, grade_id: int) -> dict:
        """Получение одной оценки по ID."""
        self.cursor.execute("""
            SELECT g.*,
                   s.last_name || ' ' || s.first_name as student_name,
                   d.name as discipline_name,
                   sem.name as semester_name
            FROM grades g
            LEFT JOIN students s ON g.student_id = s.id
            LEFT JOIN disciplines d ON g.discipline_id = d.id
            LEFT JOIN semesters sem ON g.semester_id = sem.id
            WHERE g.id = ?
        """, (grade_id,))
        result = self.cursor.fetchone()
        return dict(result) if result else None

    def update_grade(self, grade_id: int, student_id: int, discipline_id: int,
                     semester_id: int, grade_type: str, grade: str,
                     date_eval: str, comment: str = None):
        """Обновление оценки."""
        if grade_type == 'exam':
            grade_int = int(grade)
        else:
            grade_int = 5 if grade.lower() in ['зачтено', 'з', 'зачет'] else 2
        
        self.cursor.execute("""
            UPDATE grades
            SET student_id = ?, discipline_id = ?, semester_id = ?,
                grade_type = ?, grade = ?, date_eval = ?, comment = ?
            WHERE id = ?
        """, (student_id, discipline_id, semester_id, grade_type, grade_int, date_eval, comment, grade_id))
        self.connection.commit()

    def delete_grade(self, grade_id: int):
        """Удаление оценки."""
        self.cursor.execute("DELETE FROM grades WHERE id = ?", (grade_id,))
        self.connection.commit()

    def get_average_grade_by_group(self, group_id: int,
                                   semester_id: int = None) -> float:
        """Расчёт средней успеваемости по группе."""
        params = [group_id]
        query = """
            SELECT AVG(g.grade) as avg_grade
            FROM grades g
            JOIN students s ON g.student_id = s.id
            WHERE s.group_id = ?
        """
        if semester_id:
            query += " AND g.semester_id = ?"
            params.append(semester_id)

        self.cursor.execute(query, params)
        result = self.cursor.fetchone()['avg_grade']
        return round(result, 2) if result else 0.0

    def get_average_grade_by_discipline(self, discipline_id: int,
                                        semester_id: int = None) -> float:
        """Расчёт средней успеваемости по дисциплине."""
        params = [discipline_id]
        query = """
            SELECT AVG(g.grade) as avg_grade
            FROM grades g
            WHERE g.discipline_id = ?
        """
        if semester_id:
            query += " AND g.semester_id = ?"
            params.append(semester_id)

        self.cursor.execute(query, params)
        result = self.cursor.fetchone()['avg_grade']
        return round(result, 2) if result else 0.0

    def get_debtors(self, semester_id: int = None, grade_type: str = None) -> List[dict]:
        """Поиск должников (студенты с оценкой 2 или не зачтено)."""
        query = """
            SELECT DISTINCT s.id, s.last_name, s.first_name, s.patronymic,
                   g.name as group_name,
                   COUNT(gd.id) as debt_count
            FROM students s
            JOIN groups g ON s.group_id = g.id
            JOIN grades gd ON s.id = gd.student_id
            WHERE gd.grade IN (2, 3)
        """
        params = []
        if semester_id:
            query += " AND gd.semester_id = ?"
            params.append(semester_id)
        if grade_type:
            query += " AND gd.grade_type = ?"
            params.append(grade_type)

        query += " GROUP BY s.id ORDER BY g.name, s.last_name"

        self.cursor.execute(query, params)
        return [dict(row) for row in self.cursor.fetchall()]

    def get_semester_report(self, semester_id: int) -> dict:
        """Отчёт по успеваемости за семестр."""
        # Общая статистика
        self.cursor.execute("""
            SELECT 
                COUNT(DISTINCT g.student_id) as students_count,
                COUNT(g.id) as grades_count,
                AVG(g.grade) as avg_grade,
                SUM(CASE WHEN g.grade = 5 THEN 1 ELSE 0 END) as excellent,
                SUM(CASE WHEN g.grade = 4 THEN 1 ELSE 0 END) as good,
                SUM(CASE WHEN g.grade = 3 THEN 1 ELSE 0 END) as satisfactory,
                SUM(CASE WHEN g.grade = 2 THEN 1 ELSE 0 END) as poor
            FROM grades g
            WHERE g.semester_id = ?
        """, (semester_id,))
        stats = dict(self.cursor.fetchone())

        # Статистика по группам
        self.cursor.execute("""
            SELECT g.name as group_name,
                   COUNT(DISTINCT g2.student_id) as students_count,
                   AVG(g2.grade) as avg_grade
            FROM groups g
            JOIN students s ON g.id = s.group_id
            JOIN grades g2 ON s.id = g2.student_id
            WHERE g2.semester_id = ?
            GROUP BY g.id
            ORDER BY avg_grade DESC
        """, (semester_id,))
        groups_stats = [dict(row) for row in self.cursor.fetchall()]

        return {
            'general': stats,
            'groups': groups_stats
        }

    def get_statistics(self) -> dict:
        """Получение общей статистики по БД."""
        self.cursor.execute("SELECT COUNT(*) FROM students")
        students_count = self.cursor.fetchone()[0]

        self.cursor.execute("SELECT COUNT(*) FROM teachers")
        teachers_count = self.cursor.fetchone()[0]

        self.cursor.execute("SELECT COUNT(*) FROM groups")
        groups_count = self.cursor.fetchone()[0]

        self.cursor.execute("SELECT COUNT(*) FROM disciplines")
        disciplines_count = self.cursor.fetchone()[0]

        self.cursor.execute("SELECT COUNT(*) FROM grades")
        grades_count = self.cursor.fetchone()[0]

        return {
            'students': students_count,
            'teachers': teachers_count,
            'groups': groups_count,
            'disciplines': disciplines_count,
            'grades': grades_count
        }

    # ==================== РЕЗЕРВНОЕ КОПИРОВАНИЕ ====================

    def backup_database(self, backup_path: str) -> bool:
        """
        Создание резервной копии базы данных.

        Args:
            backup_path: Путь для сохранения копии.

        Returns:
            True при успехе, False при ошибке.
        """
        try:
            shutil.copy2(self.db_path, backup_path)
            return True
        except Exception as e:
            print(f"Ошибка резервного копирования: {e}")
            return False

    def close(self) -> None:
        """Закрытие подключения к БД."""
        if self.connection:
            self.connection.close()
            self.connection = None
            self.cursor = None

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()


# ==================== ПРИМЕРЫ ИСПОЛЬЗОВАНИЯ ====================

if __name__ == "__main__":
    # Пример использования базы данных

    # Создание экземпляра БД
    db = Database()

    # Пример 1: Авторизация
    print("=== Пример авторизации ===")
    user = db.authenticate("admin", "admin123")
    print(f"Авторизация администратора: {user}")

    # Пример 2: Добавление факультета и специальности
    print("\n=== Добавление данных ===")
    db.cursor.execute(
        "INSERT INTO faculties (name, dean) VALUES ('Инженерный', 'Смирнов А.А.')",
    )
    db.connection.commit()

    # Получаем ID факультета
    db.cursor.execute("SELECT id FROM faculties WHERE name = 'Инженерный'")
    faculty_id = db.cursor.fetchone()[0]

    db.cursor.execute(
        "INSERT INTO specialties (faculty_id, code, name) VALUES (?, '12.03.01', 'Фотоника')",
        (faculty_id,)
    )
    db.connection.commit()

    # Получаем ID специальности
    db.cursor.execute("SELECT id FROM specialties WHERE code = '12.03.01'")
    specialty_id = db.cursor.fetchone()[0]

    # Пример 3: Добавление группы
    print("Добавление группы...")
    group_id = db.add_group("ПИ-21", specialty_id, 2021)
    print(f"Создана группа с ID: {group_id}")

    # Пример 4: Добавление студента
    print("Добавление студента...")
    try:
        student_id = db.add_student(
            last_name="Иванов",
            first_name="Иван",
            patronymic="Иванович",
            birth_date="2002-05-15",
            group_id=group_id,
            phone="+79001234567",
            email="ivanov@example.com"
        )
        print(f"Создан студент с ID: {student_id}")
    except Exception as e:
        print(f"Ошибка: {e}")

    # Пример 5: Добавление преподавателя
    print("Добавление преподавателя...")
    teacher_id = db.add_teacher(
        last_name="Петров",
        first_name="Петр",
        patronymic="Петрович",
        position="Доцент",
        email="petrov@example.com"
    )
    print(f"Создан преподаватель с ID: {teacher_id}")

    # Пример 6: Добавление дисциплины
    print("Добавление дисциплины...")
    discipline_id = db.add_discipline(
        name="Базы данных",
        code="BD-101",
        credits=6
    )
    print(f"Создана дисциплина с ID: {discipline_id}")

    # Пример 7: Выставление оценки
    print("Выставление оценки...")
    db.cursor.execute("SELECT id FROM semesters WHERE name = '1 семестр 2024-2025'")
    semester_id = db.cursor.fetchone()[0]

    db.add_grade(
        student_id=student_id,
        discipline_id=discipline_id,
        semester_id=semester_id,
        grade=5,
        date_eval="2024-12-15",
        comment="Отличная работа"
    )
    print("Оценка выставлена!")

    # Пример 8: Просмотр оценок студента
    print("\n=== Оценки студента ===")
    grades = db.get_student_grades(student_id)
    for grade in grades:
        print(f"{grade['discipline_name']}: {grade['grade']} ({grade['semester_name']})")

    # Пример 9: Средний балл
    print("\n=== Статистика ===")
    avg = db.get_average_grade_by_group(group_id)
    print(f"Средний балл группы: {avg}")

    # Пример 10: Статистика по БД
    stats = db.get_statistics()
    print(f"\nОбщая статистика: {stats}")

    # Создание резервной копии
    db.backup_database("university_backup.db")
    print("\nРезервная копия создана: university_backup.db")

    # Закрытие подключения
    db.close()
    print("\nПодключение закрыто.")
