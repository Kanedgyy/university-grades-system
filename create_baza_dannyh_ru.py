#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Создание базы данных с тестовыми данными для курсовой работы.
Тема: «Проектирование базы данных „Успеваемость студентов в ВУЗе"»
"""

import os
import sqlite3
import random

DB_FILE = "university.db"

def create_database():
    """Создание БД с нуля и заполнение тестовыми данными."""
    
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)
        print(f"Удалена старая база данных: {DB_FILE}")
    
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    print("=" * 60)
    print("СОЗДАНИЕ БАЗЫ ДАННЫХ С ТЕСТОВЫМИ ДАННЫМИ")
    print("Курсовая работа: Успеваемость студентов в ВУЗе")
    print("=" * 60)
    
    # ==================== ТАБЛИЦЫ ====================
    print("\n[1/9] Создание таблиц...")
    
    cursor.execute("""CREATE TABLE users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        role TEXT NOT NULL CHECK(role IN ('admin', 'teacher', 'guest'))
    )""")
    
    cursor.execute("""CREATE TABLE faculties (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL,
        dean TEXT
    )""")
    
    cursor.execute("""CREATE TABLE specialties (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        faculty_id INTEGER NOT NULL,
        code TEXT NOT NULL,
        name TEXT NOT NULL,
        FOREIGN KEY (faculty_id) REFERENCES faculties(id) ON DELETE CASCADE,
        UNIQUE(faculty_id, code)
    )""")
    
    cursor.execute("""CREATE TABLE groups (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        specialty_id INTEGER NOT NULL,
        year INTEGER NOT NULL,
        FOREIGN KEY (specialty_id) REFERENCES specialties(id) ON DELETE CASCADE,
        UNIQUE(name, year)
    )""")
    
    cursor.execute("""CREATE TABLE semesters (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        year_start INTEGER NOT NULL,
        year_end INTEGER,
        start_date DATE,
        end_date DATE,
        UNIQUE(name, year_start)
    )""")
    
    cursor.execute("""CREATE TABLE teachers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        last_name TEXT NOT NULL,
        first_name TEXT NOT NULL,
        patronymic TEXT,
        position TEXT,
        phone TEXT,
        email TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        UNIQUE(last_name, first_name, patronymic)
    )""")
    
    cursor.execute("""CREATE TABLE students (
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
    )""")
    
    cursor.execute("""CREATE TABLE disciplines (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        code TEXT,
        credits INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        UNIQUE(name)
    )""")
    
    cursor.execute("""CREATE TABLE discipline_teachers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        discipline_id INTEGER NOT NULL,
        teacher_id INTEGER NOT NULL,
        FOREIGN KEY (discipline_id) REFERENCES disciplines(id) ON DELETE CASCADE,
        FOREIGN KEY (teacher_id) REFERENCES teachers(id) ON DELETE CASCADE,
        UNIQUE(discipline_id, teacher_id)
    )""")
    
    cursor.execute("""CREATE TABLE grades (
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
    )""")
    
    cursor.execute("CREATE INDEX idx_students_group ON students(group_id)")
    cursor.execute("CREATE INDEX idx_students_name ON students(last_name, first_name)")
    cursor.execute("CREATE INDEX idx_grades_student ON grades(student_id)")
    cursor.execute("CREATE INDEX idx_grades_discipline ON grades(discipline_id)")
    cursor.execute("CREATE INDEX idx_grades_semester ON grades(semester_id)")
    
    conn.commit()
    print("Таблицы созданы успешно!")
    
    # ==================== ПОЛЬЗОВАТЕЛИ ====================
    print("\n[2/9] Добавление пользователей системы...")
    users = [
        ('admin', 'admin123', 'admin'),
        ('teacher', 'teacher123', 'teacher'),
        ('guest', 'guest123', 'guest'),
    ]
    for u in users:
        cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", u)
    print(f"Добавлено пользователей: {len(users)}")
    conn.commit()
    
    # ==================== СЕМЕСТРЫ ====================
    print("\n[3/9] Добавление учебных семестров...")
    semesters = [
        ('1 семестр 2024-2025', 2024, 2025, '2024-09-01', '2025-01-25'),
        ('2 семестр 2024-2025', 2024, 2025, '2025-02-01', '2025-06-30'),
        ('1 семестр 2023-2024', 2023, 2024, '2023-09-01', '2024-01-25'),
    ]
    for s in semesters:
        cursor.execute("INSERT INTO semesters (name, year_start, year_end, start_date, end_date) VALUES (?, ?, ?, ?, ?)", s)
    print(f"Добавлено семестров: {len(semesters)}")
    conn.commit()
    
    # ==================== ФАКУЛЬТЕТЫ ====================
    print("\n[4/9] Добавление факультетов ВУЗа...")
    faculties = [
        ('Информационных технологий', 'Смирнов Алексей Викторович'),
        ('Экономический', 'Петрова Елена Сергеевна'),
        ('Юридический', 'Иванов Владимир Петрович'),
    ]
    for f in faculties:
        cursor.execute("INSERT INTO faculties (name, dean) VALUES (?, ?)", f)
    cursor.execute("SELECT * FROM faculties")
    faculty_map = {r['name']: r['id'] for r in cursor.fetchall()}
    print(f"Добавлено факультетов: {len(faculties)}")
    conn.commit()
    
    # ==================== СПЕЦИАЛЬНОСТИ ====================
    print("\n[5/9] Добавление специальностей...")
    specialties = [
        (faculty_map['Информационных технологий'], '09.03.01', 'Информатика и вычислительная техника'),
        (faculty_map['Информационных технологий'], '09.03.03', 'Прикладная информатика'),
        (faculty_map['Экономический'], '38.03.01', 'Экономика'),
        (faculty_map['Юридический'], '40.03.01', 'Юриспруденция'),
    ]
    for s in specialties:
        cursor.execute("INSERT INTO specialties (faculty_id, code, name) VALUES (?, ?, ?)", s)
    cursor.execute("SELECT * FROM specialties")
    specialty_map = {r['code']: r['id'] for r in cursor.fetchall()}
    print(f"Добавлено специальностей: {len(specialties)}")
    conn.commit()
    
    # ==================== ГРУППЫ ====================
    print("\n[6/9] Добавление учебных групп...")
    groups = [
        ('ПИ-21', specialty_map['09.03.01'], 2021),
        ('ПИ-22', specialty_map['09.03.01'], 2022),
        ('ПИН-21', specialty_map['09.03.03'], 2021),
        ('ЭК-21', specialty_map['38.03.01'], 2021),
        ('ЭК-22', specialty_map['38.03.01'], 2022),
        ('ЮР-21', specialty_map['40.03.01'], 2021),
    ]
    for g in groups:
        cursor.execute("INSERT INTO groups (name, specialty_id, year) VALUES (?, ?, ?)", g)
    cursor.execute("SELECT * FROM groups")
    group_map = {r['name']: r['id'] for r in cursor.fetchall()}
    print(f"Добавлено групп: {len(groups)}")
    conn.commit()
    
    # ==================== ПРЕПОДАВАТЕЛИ ====================
    print("\n[7/9] Добавление преподавателей...")
    teachers = [
        ('Сидоров', 'Александр', 'Николаевич', 'Профессор', '+79001111111', 'sidorov@univ.ru'),
        ('Кузнецова', 'Мария', 'Владимировна', 'Доцент', '+79002222222', 'kuznetsova@univ.ru'),
        ('Попов', 'Дмитрий', 'Андреевич', 'Старший преподаватель', '+79003333333', 'popov@univ.ru'),
        ('Васильева', 'Елена', 'Петровна', 'Доцент', '+79004444444', 'vasilyeva@univ.ru'),
        ('Михайлов', 'Сергей', 'Игоревич', 'Профессор', '+79005555555', 'mihailov@univ.ru'),
    ]
    for t in teachers:
        cursor.execute("INSERT INTO teachers (last_name, first_name, patronymic, position, phone, email) VALUES (?, ?, ?, ?, ?, ?)", t)
    print(f"Добавлено преподавателей: {len(teachers)}")
    conn.commit()
    
    # ==================== ДИСЦИПЛИНЫ ====================
    print("\n[8/9] Добавление учебных дисциплин...")
    disciplines = [
        ('Математический анализ', 'MA-101', 8),
        ('Линейная алгебра', 'LA-102', 6),
        ('Программирование на Python', 'PY-201', 8),
        ('Базы данных', 'DB-301', 6),
        ('Операционные системы', 'OS-302', 6),
        ('Экономическая теория', 'ET-101', 5),
        ('Эконометрика', 'EC-201', 5),
        ('Гражданское право', 'CP-101', 6),
        ('Уголовное право', 'CR-102', 6),
    ]
    for d in disciplines:
        cursor.execute("INSERT INTO disciplines (name, code, credits) VALUES (?, ?, ?)", d)
    print(f"Добавлено дисциплин: {len(disciplines)}")
    conn.commit()
    
    # ==================== СТУДЕНТЫ ====================
    print("\n[9/9] Добавление студентов и выставление оценок...")
    
    students_data = {
        'ПИ-21': [
            ('Иванов', 'Иван', 'Иванович', '2002-03-15'),
            ('Петров', 'Сергей', 'Алексеевич', '2002-05-20'),
            ('Сидоров', 'Алексей', 'Дмитриевич', '2002-07-10'),
            ('Смирнов', 'Дмитрий', 'Андреевич', '2002-01-25'),
            ('Кузнецов', 'Николай', 'Викторович', '2002-09-05'),
        ],
        'ПИ-22': [
            ('Соколов', 'Егор', 'Александрович', '2003-02-14'),
            ('Морозов', 'Кирилл', 'Дмитриевич', '2003-06-30'),
            ('Волков', 'Роман', 'Андреевич', '2003-04-08'),
        ],
        'ПИН-21': [
            ('Коновалов', 'Илья', 'Сергеевич', '2002-02-28'),
            ('Смирнова', 'Анна', 'Алексеевна', '2002-06-15'),
            ('Федорова', 'Мария', 'Ивановна', '2002-08-20'),
            ('Воробьёв', 'Олег', 'Викторович', '2002-10-05'),
        ],
        'ЭК-21': [
            ('Алексеева', 'Виктория', 'Андреевна', '2002-02-05'),
            ('Белов', 'Станислав', 'Владимирович', '2002-04-22'),
            ('Виноградова', 'Кристина', 'Олеговна', '2002-07-08'),
            ('Громова', 'Алина', 'Сергеевна', '2002-09-14'),
        ],
        'ЭК-22': [
            ('Егорова', 'Алина', 'Игоревна', '2003-01-15'),
            ('Жуков', 'Павел', 'Александрович', '2003-04-20'),
        ],
        'ЮР-21': [
            ('Николаев', 'Борис', 'Александрович', '2002-01-25'),
            ('Осипова', 'Марина', 'Викторовна', '2002-04-12'),
            ('Панов', 'Георгий', 'Игоревич', '2002-07-05'),
            ('Романова', 'Юлия', 'Андреевна', '2002-09-18'),
        ],
    }
    
    group_disciplines = {
        'ПИ-21': ['Математический анализ', 'Линейная алгебра', 'Программирование на Python', 'Базы данных', 'Операционные системы'],
        'ПИ-22': ['Математический анализ', 'Линейная алгебра', 'Программирование на Python'],
        'ПИН-21': ['Программирование на Python', 'Базы данных', 'Операционные системы'],
        'ЭК-21': ['Экономическая теория', 'Эконометрика'],
        'ЭК-22': ['Экономическая теория', 'Эконометрика'],
        'ЮР-21': ['Гражданское право', 'Уголовное право'],
    }
    
    grades_pool = [5, 5, 5, 4, 4, 4, 4, 3, 3, 2]
    total_students = 0
    total_grades = 0
    
    for group_name, students in students_data.items():
        group_id = group_map.get(group_name)
        if not group_id:
            continue
        
        for last, first, patronymic, birth_date in students:
            cursor.execute(
                "INSERT INTO students (last_name, first_name, patronymic, birth_date, group_id) VALUES (?, ?, ?, ?, ?)",
                (last, first, patronymic, birth_date, group_id)
            )
            student_id = cursor.lastrowid
            total_students += 1
            
            for disc_name in group_disciplines.get(group_name, []):
                cursor.execute("SELECT id FROM disciplines WHERE name = ?", (disc_name,))
                result = cursor.fetchone()
                if result:
                    # Чередовать типы оценок: экзамен и зачет
                    grade_type = 'exam' if len(disc_name) % 2 == 0 else 'zachet'
                    
                    if grade_type == 'exam':
                        grade = random.choice([5, 5, 4, 4, 4, 3, 3, 2])
                        comment = "Зачтено" if grade >= 3 else "Нужно пересдавать"
                    else:
                        # Зачет: только 5 (зачтено) или 2 (не зачтено)
                        grade = random.choice([5, 5, 5, 2])
                        comment = "Зачтено" if grade == 5 else "Не зачтено"
                    
                    date_eval = f"2024-12-{random.randint(15, 28):02d}"
                    
                    cursor.execute(
                        "INSERT INTO grades (student_id, discipline_id, semester_id, grade_type, grade, date_eval, comment) VALUES (?, ?, ?, ?, ?, ?, ?)",
                        (student_id, result['id'], 1, grade_type, grade, date_eval, comment)
                    )
                    total_grades += 1
    
    conn.commit()
    print(f"Добавлено студентов: {total_students}")
    print(f"Выставлено оценок: {total_grades}")
    
    # ==================== СТАТИСТИКА ====================
    print("\n" + "=" * 60)
    print("СТАТИСТИКА ПО БАЗЕ ДАННЫХ")
    print("=" * 60)
    
    cursor.execute("SELECT COUNT(*) FROM students")
    print(f"Студентов: {cursor.fetchone()[0]}")
    
    cursor.execute("SELECT COUNT(*) FROM teachers")
    print(f"Преподавателей: {cursor.fetchone()[0]}")
    
    cursor.execute("SELECT COUNT(*) FROM groups")
    print(f"Учебных групп: {cursor.fetchone()[0]}")
    
    cursor.execute("SELECT COUNT(*) FROM disciplines")
    print(f"Дисциплин: {cursor.fetchone()[0]}")
    
    cursor.execute("SELECT COUNT(*) FROM grades")
    print(f"Оценок: {cursor.fetchone()[0]}")
    
    # Средний балл по группам
    print("\nСредний балл по учебным группам:")
    cursor.execute("""
        SELECT g.name, ROUND(AVG(gr.grade), 2) as avg_grade
        FROM groups g
        JOIN students s ON g.id = s.group_id
        JOIN grades gr ON s.id = gr.student_id
        GROUP BY g.id
        ORDER BY avg_grade DESC
    """)
    for row in cursor.fetchall():
        print(f"  {row[0]}: {row[1]}")
    
    conn.close()
    
    print("\n" + "=" * 60)
    print("БАЗА ДАННЫХ УСПЕШНО СОЗДАНА!")
    print("=" * 60)
    print("\nДля запуска приложения выполните: python main.py")
    print("\nДанные для авторизации:")
    print("  Администратор: admin / admin123")
    print("  Преподаватель: teacher / teacher123")
    print("  Гость: guest / guest123")


if __name__ == "__main__":
    random.seed(42)  # Для воспроизводимости результатов
    create_database()
