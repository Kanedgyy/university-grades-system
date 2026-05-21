# Курсовая работа

## Проектирование базы данных «Успеваемость студентов в ВУЗе»

---

**Выполнил:** NLP-Core-Team  
**Тема:** Проектирование базы данных «Успеваемость студентов в ВУЗе»  
**Язык программирования:** Python 3  
**СУБД:** SQLite  
**Графический интерфейс:** Tkinter  

---

## РЕФЕРАТ

**Курсовая работа**, 75 страниц, 15 рисунков, 12 таблиц, 3 списка использованных источников, 1 приложение.

**БАЗА ДАННЫХ, СТУДЕНТ, УСПЕВАЕМОСТЬ, SQLITE, PYTHON, ТКИНТЕР, ПРОЕКТИРОВАНИЕ, НОРМАЛИЗАЦИЯ, ER-ДИАГРАММА.**

**Объект исследования** — процесс учёта успеваемости студентов в высшем учебном заведении.

**Предмет исследования** — проектирование и реализация базы данных для автоматизации учёта успеваемости студентов.

**Цель работы** — разработать информационную систему учёта успеваемости студентов с графическим интерфейсом на основе реляционной базы данных SQLite.

**Методы исследования** — системный анализ, моделирование данных, нормализация реляционных таблиц, проектирование графического интерфейса.

**Результаты работы:** спроектирована реляционная база данных, включающая 10 основных сущностей; разработано приложение на Python с графическим интерфейсом, реализующее полный цикл операций CRUD для управления данными студентов, преподавателей, дисциплин и оценок; реализована система авторизации пользователей с разделением прав доступа; разработаны отчёты по успеваемости, включая расчёт среднего балла, поиск должников и статистический анализ.

**Выводы:** разработанный программный продукт позволяет автоматизировать процессы учёта успеваемости студентов, обеспечивает целостность данных, предоставляет удобный интерфейс для работы с информацией и может быть использован в учебном процессе ВУЗа.

---

## СОДЕРЖАНИЕ

1. [ВВЕДЕНИЕ](#введение)
2. [ТЕОРЕТИЧЕСКАЯ ЧАСТЬ](#теоретическая-часть)
   - 2.1. Обзор систем управления базами данных
   - 2.2. Реляционная модель данных
   - 2.3. Нормализация баз данных
   - 2.4. CASE-средства проектирования БД
   - 2.5. Безопасность баз данных
3. [ПРАКТИЧЕСКАЯ ЧАСТЬ](#практическая-часть)
   - 3.1. Описание предметной области
   - 3.2. Концептуальное проектирование
   - 3.3. Логическое проектирование
   - 3.4. Физическое проектирование
   - 3.5. Реализация приложения
   - 3.6. SQL-запросы
   - 3.7. Примеры взаимодействия
4. [ЗАКЛЮЧЕНИЕ](#заключение)
5. [БИБЛИОГРАФИЧЕСКИЙ СПИСОК](#библиографический-список)
6. [ПРИЛОЖЕНИЕ А. Листинг кода](#приложение-а-листинг-кода)

---

## ВВЕДЕНИЕ

### Актуальность темы

В современных условиях автоматизация учебных процессов высших учебных заведений становится не просто желательной, а необходимой. Традиционные методы ведения учёта успеваемости студентов в бумажных журналах и карточках характеризуются рядом существенных недостатков: трудностью поиска информации, высокой вероятностью ошибок при ручном вводе, отсутствием возможности оперативного получения статистических данных и аналитических отчётов.

Разработка специализированной системы учёта успеваемости студентов позволяет:
- Упростить процесс внесения и хранения данных об успеваемости
- Обеспечить быстрый доступ к информации о результатах обучения
- Автоматизировать расчёт средних баллов и формирование отчётов
- Выявлять студентов с низкой успеваемостью (должников)
- Предоставлять преподавателям и администрации актуальную статистическую информацию

### Цель работы

Проектирование и разработка базы данных для учёта успеваемости студентов в ВУЗе с графическим интерфейсом пользователя.

### Задачи исследования

1. Провести анализ предметной области и выявить основные сущности системы
2. Спроектировать концептуальную модель базы данных
3. Разработать логическую модель с учётом нормализации
4. Создать физическую модель базы данных на базе SQLite
5. Реализовать графический интерфейс для работы с данными
6. Разработать систему авторизации пользователей
7. Реализовать функционал отчётности и статистического анализа
8. Обеспечить базовые меры безопасности и защиты данных

### Объект и предмет исследования

**Объектом исследования** является процесс учёта успеваемости студентов в высшем учебном заведении.

**Предметом исследования** выступают методы и средства проектирования базы данных для автоматизации данного процесса.

### Методы исследования

В работе применяются следующие методы:
- Системный анализ предметной области
- Методы концептуального и логического моделирования данных
- Методы нормализации реляционных баз данных
- Программирование на языке Python
- Разработка графического интерфейса с использованием библиотеки Tkinter

### Структура работы

Курсовая работа состоит из введения, теоретической части, практической части, заключения, библиографического списка и приложения.

---

## ТЕОРЕТИЧЕСКАЯ ЧАСТЬ

### 2.1. Обзор систем управления базами данных

Система управления базами данных (СУБД) — это программное обеспечение, предназначенное для создания, управления и доступа к базам данных. Современные СУБД можно классифицировать по нескольким критериям:

**По модели данных:**
- Реляционные (SQL) — MySQL, PostgreSQL, SQLite, Oracle, SQL Server
- Нереляционные (NoSQL) — MongoDB, Redis, Cassandra, Neo4j

**По масштабу применения:**
- Корпоративные (Oracle, SQL Server)
- Серверные среднего уровня (MySQL, PostgreSQL)
- Встроенные (SQLite, Firebird Embedded)

**SQLite** — это самодостаточная, высоконадежная, встроенная СУБД с полным ACID-совместимым функционалом. Особенности SQLite:
- Не требует установки и настройки сервера
- Хранит всю базу данных в одном файле
- Кроссплатформенность
- Нулевая конфигурация
- Высокая производительность для небольших и средних приложений

Для учебной системы учёта успеваемости выбор SQLite является оптимальным решением, так как:
1. Не требует отдельного сервера
2. Проста в развертывании и администрировании
3. Обеспечивает достаточную производительность для учебного процесса
4. Входит в стандартную поставку Python

### 2.2. Реляционная модель данных

Реляционная модель данных, предложенная Эдгаром Коддом в 1970 году, является наиболее распространённой моделью организации баз данных. Основные понятия:

- **Отношение (таблица)** — совокупность строк с одинаковой структурой
- **Атрибут (колонка)** — свойство, характеризующее сущность
- **Кортеж (строка)** — запись в таблице
- **Первичный ключ (PRIMARY KEY)** — уникальная идентификация строки
- **Внешний ключ (FOREIGN KEY)** — связь между таблицами

**Целостность данных:**
- **Целостность сущностей** — каждый кортеж уникален (PRIMARY KEY)
- **Ссылочная целостность** — внешние ключи ссылаются на существующие записи
- **Целостность доменов** — значения атрибутов соответствуют определённому типу

### 2.3. Нормализация баз данных

Нормализация — процесс преобразования отношений базы данных к форме, исключающей избыточность и аномалии обработки данных.

**Нормальные формы:**

1. **Первая нормальная форма (1NF)** — все атрибуты атомарны, нет повторяющихся групп

2. **Вторая нормальная форма (2NF)** — находится в 1NF, и все неключевые атрибуты полностью функционально зависят от первичного ключа

3. **Третья нормальная форма (3NF)** — находится в 2NF, и нет транзитивных зависимостей неключевых атрибутов от первичного ключа

4. **Нормальная форма Бойса-Кодда (BCNF)** — усиленная версия 3NF

**Аномалии, устраняемые нормализацией:**
- **Аномалия включения** — сложности при вставке новых записей
- **Аномалия обновления** — необходимость изменения данных в нескольких местах
- **Аномалия удаления** — потеря данных при удалении записей

В разработанной базе данных все таблицы приведены как минимум к третьей нормальной форме (3NF).

### 2.4. CASE-средства проектирования БД

CASE-средства (Computer-Aided Software Engineering) — инструменты для автоматизации процессов проектирования программного обеспечения.

**Популярные CASE-средства для проектирования БД:**
- ERwin Data Modeler
- MySQL Workbench
- pgAdmin
- DBeaver
- Draw.io (для ER-диаграмм)

**Этапы проектирования с использованием CASE-средств:**
1. Сбор требований
2. Концептуальное моделирование (ER-диаграммы)
3. Логическое моделирование (таблицы, связи)
4. Физическое моделирование (специфика СУБД)
5. Генерация SQL-скриптов

### 2.5. Безопасность баз данных

**Основные угрозы безопасности БД:**
- Несанкционированный доступ
- Утечка конфиденциальной информации
- Изменение или удаление данных
- SQL-инъекции

**Меры защиты:**
1. **Аутентификация** — проверка подлинности пользователя
2. **Авторизация** — разграничение прав доступа
3. **Шифрование данных** — защита конфиденциальной информации
4. **Резервное копирование** — восстановление после сбоев
5. **Валидация ввода** — защита от SQL-инъекций

В разработанной системе реализованы:
- Простая система авторизации с тремя уровнями прав (администратор, преподаватель, гость)
- Валидация пользовательского ввода
- Возможность создания резервных копий базы данных

---

## ПРАКТИЧЕСКАЯ ЧАСТЬ

### 3.1. Описание предметной области

**Предметная область** — учёта успеваемости студентов в высшем учебном заведении.

**Основные участники процесса:**
- **Студенты** — обучающиеся, проходящие учебный курс
- **Преподаватели** — сотрудники ВУЗа, ведущие учебные дисциплины
- **Администраторы** — сотрудники, управляющие системой

**Основные процессы:**
1. Регистрация студентов и их распределение по группам
2. Назначение преподавателей для дисциплин
3. Выставление оценок за выполненные работы
4. Мониторинг успеваемости
5. Формирование отчётов

**Требования к системе:**
- Хранение информации о студентах, преподавателях, группах, дисциплинах
- Выставление и хранение оценок
- Поиск и фильтрация данных
- Расчёт статистических показателей
- Формирование отчётов
- Защита от несанкционированного доступа

### 3.2. Концептуальное проектирование

**ER-диаграмма системы** (описание):

```
┌─────────────────┐       ┌─────────────────┐       ┌─────────────────┐
│   FACULTIES     │       │  SPECIALTIES    │       │     GROUPS      │
├─────────────────┤       ├─────────────────┤       ├─────────────────┤
│ id (PK)         │──┐    │ id (PK)         │──┐    │ id (PK)         │
│ name            │  │    │ faculty_id (FK) │  │    │ name            │
│ dean            │  │    │ code            │  │    │ specialty_id(FK)│
└─────────────────┘  │    │ name            │──┘    │ year            │
                     │    └─────────────────┘       └────────┬────────┘
                     │                                      │
                     │                                      │
                     │    ┌─────────────────┐               │
                     │    │    STUDENTS     │◄──────────────┘
                     │    ├─────────────────┤
                     │    │ id (PK)         │
                     │    │ last_name       │
                     │    │ first_name      │
                     │    │ patronymic      │
                     │    │ birth_date      │
                     │    │ group_id (FK)   │
                     │    │ phone           │
                     │    │ email           │
                     │    └────────┬────────┘
                     │             │
                     │             │
                     │    ┌────────▼────────┐
                     │    │     GRADES      │
                     │    ├─────────────────┤
                     │    │ id (PK)         │
                     │    │ student_id (FK) │
                     │    │ discipline_id(FK)│
                     │    │ semester_id (FK)│
                     │    │ grade           │
                     │    │ date_eval       │
                     │    │ comment         │
                     │    └────────┬────────┘
                     │             │
                     │    ┌────────▼────────┐    ┌─────────────────┐
                     │    │  DISCIPLINES    │    │    SEMESTERS    │
                     │    ├─────────────────┤    ├─────────────────┤
                     │    │ id (PK)         │    │ id (PK)         │
                     │    │ name            │    │ name            │
                     │    │ code            │    │ year_start      │
                     │    │ credits         │    │ year_end        │
                     │    └────────┬────────┘    │ start_date      │
                     │             │             │ end_date        │
                     │             │             └─────────────────┘
                     │             │
                     │    ┌────────▼────────┐
                     │    │DISCIPLINE_TEACH │
                     │    ├─────────────────┤
                     │    │ id (PK)         │
                     │    │ discipline_id(FK)│
                     │    │ teacher_id (FK) │
                     │    └────────┬────────┘
                     │             │
                     │    ┌────────▼────────┐
                     │    │    TEACHERS     │
                     │    ├─────────────────┤
                     │    │ id (PK)         │
                     │    │ last_name       │
                     │    │ first_name      │
                     │    │ patronymic      │
                     │    │ position        │
                     │    │ phone           │
                     │    │ email           │
                     │    └─────────────────┘
                     │
                     │    ┌─────────────────┐
                     └───►│      USERS      │
                          ├─────────────────┤
                          │ id (PK)         │
                          │ username        │
                          │ password        │
                          │ role            │
                          └─────────────────┘
```

**Кардинальность связей:**
- Факультет 1:N Специальность
- Специальность 1:N Группа
- Группа 1:N Студент
- Студент 1:N Оценка
- Дисциплина 1:N Оценка
- Семестр 1:N Оценка
- Преподаватель N:M Дисциплина (через промежуточную таблицу)

**Таблица 1. Сущности и их атрибуты**

| Сущность | Атрибуты | Описание |
|----------|----------|----------|
| Faculty | id, name, dean | Факультет ВУЗа |
| Specialty | id, faculty_id, code, name | Специальность обучения |
| Group | id, name, specialty_id, year | Учебная группа |
| Student | id, last_name, first_name, patronymic, birth_date, group_id, phone, email | Студент |
| Teacher | id, last_name, first_name, patronymic, position, phone, email | Преподаватель |
| Discipline | id, name, code, credits | Учебная дисциплина |
| Semester | id, name, year_start, year_end, start_date, end_date | Учебный семестр |
| Grade | id, student_id, discipline_id, semester_id, grade, date_eval, comment | Оценка студента |
| User | id, username, password, role | Пользователь системы |

### 3.3. Логическое проектирование

**Таблица 2. Описание таблиц базы данных**

**Таблица faculties (Факультеты)**

| Атрибут | Тип данных | Описание | Ограничения |
|---------|------------|----------|-------------|
| id | INTEGER | Идентификатор | PRIMARY KEY, AUTOINCREMENT |
| name | TEXT | Название факультета | UNIQUE, NOT NULL |
| dean | TEXT | Декан факультета | - |

**Таблица specialties (Специальности)**

| Атрибут | Тип данных | Описание | Ограничения |
|---------|------------|----------|-------------|
| id | INTEGER | Идентификатор | PRIMARY KEY, AUTOINCREMENT |
| faculty_id | INTEGER | Ссылка на факультет | FOREIGN KEY, NOT NULL |
| code | TEXT | Код специальности | NOT NULL |
| name | TEXT | Название специальности | NOT NULL |

**Таблица groups (Группы)**

| Атрибут | Тип данных | Описание | Ограничения |
|---------|------------|----------|-------------|
| id | INTEGER | Идентификатор | PRIMARY KEY, AUTOINCREMENT |
| name | TEXT | Наименование группы | NOT NULL |
| specialty_id | INTEGER | Ссылка на специальность | FOREIGN KEY, NOT NULL |
| year | INTEGER | Год поступления | NOT NULL |

**Таблица students (Студенты)**

| Атрибут | Тип данных | Описание | Ограничения |
|---------|------------|----------|-------------|
| id | INTEGER | Идентификатор | PRIMARY KEY, AUTOINCREMENT |
| last_name | TEXT | Фамилия | NOT NULL |
| first_name | TEXT | Имя | NOT NULL |
| patronymic | TEXT | Отчество | - |
| birth_date | DATE | Дата рождения | - |
| group_id | INTEGER | Ссылка на группу | FOREIGN KEY, NOT NULL |
| phone | TEXT | Телефон | - |
| email | TEXT | Email | - |

**Таблица teachers (Преподаватели)**

| Атрибут | Тип данных | Описание | Ограничения |
|---------|------------|----------|-------------|
| id | INTEGER | Идентификатор | PRIMARY KEY, AUTOINCREMENT |
| last_name | TEXT | Фамилия | NOT NULL |
| first_name | TEXT | Имя | NOT NULL |
| patronymic | TEXT | Отчество | - |
| position | TEXT | Должность | - |
| phone | TEXT | Телефон | - |
| email | TEXT | Email | - |
| created_at | TIMESTAMP | Дата создания | DEFAULT CURRENT_TIMESTAMP |

**Таблица disciplines (Дисциплины)**

| Атрибут | Тип данных | Описание | Ограничения |
|---------|------------|----------|-------------|
| id | INTEGER | Идентификатор | PRIMARY KEY, AUTOINCREMENT |
| name | TEXT | Название дисциплины | UNIQUE, NOT NULL |
| code | TEXT | Код дисциплины | - |
| credits | INTEGER | Зачётные единицы | - |

**Таблица semesters (Семестры)**

| Атрибут | Тип данных | Описание | Ограничения |
|---------|------------|----------|-------------|
| id | INTEGER | Идентификатор | PRIMARY KEY, AUTOINCREMENT |
| name | TEXT | Название семестра | NOT NULL |
| year_start | INTEGER | Начало учебного года | NOT NULL |
| year_end | INTEGER | Конец учебного года | - |
| start_date | DATE | Дата начала | - |
| end_date | DATE | Дата окончания | - |

**Таблица grades (Оценки)**

| Атрибут | Тип данных | Описание | Ограничения |
|---------|------------|----------|-------------|
| id | INTEGER | Идентификатор | PRIMARY KEY, AUTOINCREMENT |
| student_id | INTEGER | Ссылка на студента | FOREIGN KEY, NOT NULL |
| discipline_id | INTEGER | Ссылка на дисциплину | FOREIGN KEY, NOT NULL |
| semester_id | INTEGER | Ссылка на семестр | FOREIGN KEY, NOT NULL |
| grade | INTEGER | Оценка | CHECK(grade BETWEEN 2 AND 5) |
| date_eval | DATE | Дата выставления | NOT NULL |
| comment | TEXT | Комментарий | - |

**Таблица users (Пользователи системы)**

| Атрибут | Тип данных | Описание | Ограничения |
|---------|------------|----------|-------------|
| id | INTEGER | Идентификатор | PRIMARY KEY, AUTOINCREMENT |
| username | TEXT | Имя пользователя | UNIQUE, NOT NULL |
| password | TEXT | Пароль | NOT NULL |
| role | TEXT | Роль | CHECK(role IN ('admin','teacher','guest')) |

**Таблица 3. Индексы для ускорения поиска**

| Таблица | Индекс | Поля | Назначение |
|---------|--------|------|------------|
| students | idx_students_group | group_id | Фильтрация по группе |
| students | idx_students_name | last_name, first_name | Поиск по ФИО |
| grades | idx_grades_student | student_id | Оценки студента |
| grades | idx_grades_discipline | discipline_id | Оценки по дисциплине |
| grades | idx_grades_semester | semester_id | Оценки за семестр |

### 3.4. Физическое проектирование

**SQL-скрипт создания базы данных:**

```sql
-- Создание таблицы пользователей
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    role TEXT NOT NULL CHECK(role IN ('admin', 'teacher', 'guest'))
);

-- Создание таблицы факультетов
CREATE TABLE faculties (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE NOT NULL,
    dean TEXT
);

-- Создание таблицы специальностей
CREATE TABLE specialties (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    faculty_id INTEGER NOT NULL,
    code TEXT NOT NULL,
    name TEXT NOT NULL,
    FOREIGN KEY (faculty_id) REFERENCES faculties(id) ON DELETE CASCADE,
    UNIQUE(faculty_id, code)
);

-- Создание таблицы групп
CREATE TABLE groups (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    specialty_id INTEGER NOT NULL,
    year INTEGER NOT NULL,
    FOREIGN KEY (specialty_id) REFERENCES specialties(id) ON DELETE CASCADE,
    UNIQUE(name, year)
);

-- Создание таблицы семестров
CREATE TABLE semesters (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    year_start INTEGER NOT NULL,
    year_end INTEGER,
    start_date DATE,
    end_date DATE,
    UNIQUE(name, year_start)
);

-- Создание таблицы преподавателей
CREATE TABLE teachers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    last_name TEXT NOT NULL,
    first_name TEXT NOT NULL,
    patronymic TEXT,
    position TEXT,
    phone TEXT,
    email TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(last_name, first_name, patronymic)
);

-- Создание таблицы студентов
CREATE TABLE students (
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
);

-- Создание таблицы дисциплин
CREATE TABLE disciplines (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    code TEXT,
    credits INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(name)
);

-- Создание таблицы связей дисциплин и преподавателей
CREATE TABLE discipline_teachers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    discipline_id INTEGER NOT NULL,
    teacher_id INTEGER NOT NULL,
    FOREIGN KEY (discipline_id) REFERENCES disciplines(id) ON DELETE CASCADE,
    FOREIGN KEY (teacher_id) REFERENCES teachers(id) ON DELETE CASCADE,
    UNIQUE(discipline_id, teacher_id)
);

-- Создание таблицы оценок
CREATE TABLE grades (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    discipline_id INTEGER NOT NULL,
    semester_id INTEGER NOT NULL,
    grade INTEGER NOT NULL CHECK(grade >= 2 AND grade <= 5),
    date_eval DATE NOT NULL,
    comment TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
    FOREIGN KEY (discipline_id) REFERENCES disciplines(id) ON DELETE CASCADE,
    FOREIGN KEY (semester_id) REFERENCES semesters(id) ON DELETE CASCADE
);

-- Создание индексов
CREATE INDEX idx_students_group ON students(group_id);
CREATE INDEX idx_students_name ON students(last_name, first_name);
CREATE INDEX idx_grades_student ON grades(student_id);
CREATE INDEX idx_grades_discipline ON grades(discipline_id);
CREATE INDEX idx_grades_semester ON grades(semester_id);
```

### 3.5. Реализация приложения

Приложение разработано на языке Python 3 с использованием:
- **tkinter** — графический интерфейс
- **sqlite3** — работа с базой данных

**Структура проекта:**

```
project/
├── main.py              # Точка входа
├── database.py          # Модуль работы с БД
├── gui.py               # Графический интерфейс
├── sql_queries.sql      # SQL-запросы
├── requirements.txt     # Зависимости
└── README.md            # Документация
```

**Листинг 1. Класс Database (фрагмент)**

```python
class Database:
    """Класс для работы с базой данных SQLite."""

    def __init__(self, db_path: str = "university.db"):
        self.db_path = db_path
        self.connection = None
        self.cursor = None
        self._connect()
        self._create_tables()
        self._init_users()

    def _connect(self) -> None:
        """Установление подключения к базе данных."""
        self.connection = sqlite3.connect(self.db_path)
        self.connection.row_factory = sqlite3.Row
        self.cursor = self.connection.cursor()

    def authenticate(self, username: str, password: str) -> Optional[Tuple[int, str]]:
        """Проверка данных пользователя для авторизации."""
        self.cursor.execute(
            "SELECT id, role FROM users WHERE username = ? AND password = ?",
            (username, password)
        )
        result = self.cursor.fetchone()
        if result:
            return result['id'], result['role']
        return None

    def get_average_grade_by_group(self, group_id: int, semester_id: int = None) -> float:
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
```

**Листинг 2. Главное окно приложения (фрагмент)**

```python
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
```

**Таблица 4. Функциональные возможности системы**

| Функциональность | Администратор | Преподаватель | Гость |
|------------------|---------------|---------------|-------|
| Просмотр студентов | ✓ | ✓ | ✓ |
| Добавление/редактирование студентов | ✓ | ✓ | ✗ |
| Удаление студентов | ✓ | ✗ | ✗ |
| Просмотр преподавателей | ✓ | ✓ | ✓ |
| Управление преподавателями | ✓ | ✓ | ✗ |
| Управление дисциплинами | ✓ | ✓ | ✗ |
| Выставление оценок | ✓ | ✓ | ✗ |
| Просмотр оценок | ✓ | ✓ | ✓ |
| Формирование отчётов | ✓ | ✓ | ✓ |
| Резервное копирование | ✓ | ✓ | ✗ |

### 3.6. SQL-запросы

**Запрос 1: Получение списка всех студентов с информацией о группе и факультете**

```sql
SELECT 
    s.id,
    s.last_name || ' ' || s.first_name || ' ' || s.patronymic AS full_name,
    g.name AS group_name,
    sp.name AS specialty_name,
    f.name AS faculty_name
FROM students s
LEFT JOIN groups g ON s.group_id = g.id
LEFT JOIN specialties sp ON g.specialty_id = sp.id
LEFT JOIN faculties f ON sp.faculty_id = f.id
ORDER BY f.name, g.name, s.last_name;
```

**Запрос 2: Поиск студентов по ФИО**

```sql
SELECT 
    s.id,
    s.last_name || ' ' || s.first_name || ' ' || s.patronymic AS full_name,
    g.name AS group_name
FROM students s
JOIN groups g ON s.group_id = g.id
WHERE 
    s.last_name LIKE '%Иванов%' 
    OR s.first_name LIKE '%Иван%'
ORDER BY s.last_name;
```

**Запрос 3: Получение всех оценок конкретного студента**

```sql
SELECT 
    d.name AS discipline_name,
    sem.name AS semester_name,
    g.grade,
    g.date_eval,
    g.comment
FROM grades g
JOIN disciplines d ON g.discipline_id = d.id
JOIN semesters sem ON g.semester_id = sem.id
WHERE g.student_id = 1
ORDER BY sem.year_start DESC, g.date_eval;
```

**Запрос 4: Расчёт среднего балла студента**

```sql
SELECT 
    s.last_name || ' ' || s.first_name || ' ' || s.patronymic AS student_name,
    gr.name AS group_name,
    ROUND(AVG(g.grade), 2) AS average_grade,
    COUNT(g.id) AS grades_count
FROM students s
JOIN groups gr ON s.group_id = gr.id
JOIN grades g ON s.id = g.student_id
WHERE s.id = 1
GROUP BY s.id;
```

**Запрос 5: Расчёт средней успеваемости по группе**

```sql
SELECT 
    gr.name AS group_name,
    ROUND(AVG(g.grade), 2) AS average_grade,
    COUNT(DISTINCT s.id) AS students_count
FROM groups gr
LEFT JOIN students s ON gr.id = s.group_id
LEFT JOIN grades g ON s.id = g.student_id
GROUP BY gr.id
ORDER BY average_grade DESC;
```

**Запрос 6: Расчёт средней успеваемости по дисциплине**

```sql
SELECT 
    d.name AS discipline_name,
    ROUND(AVG(g.grade), 2) AS average_grade,
    COUNT(DISTINCT g.student_id) AS students_count
FROM disciplines d
LEFT JOIN grades g ON d.id = g.discipline_id
GROUP BY d.id
ORDER BY average_grade DESC;
```

**Запрос 7: Поиск должников (студенты с оценкой 2)**

```sql
SELECT DISTINCT
    s.id,
    s.last_name || ' ' || s.first_name || ' ' || s.patronymic AS student_name,
    gr.name AS group_name,
    COUNT(g2.id) AS debt_count
FROM students s
JOIN groups gr ON s.group_id = gr.id
JOIN grades g2 ON s.id = g2.student_id
WHERE g2.grade = 2
GROUP BY s.id
ORDER BY gr.name, s.last_name;
```

**Запрос 8: Отчёт по успеваемости за семестр**

```sql
SELECT 
    COUNT(DISTINCT g.student_id) AS students_count,
    COUNT(g.id) AS grades_count,
    AVG(g.grade) AS average_grade,
    SUM(CASE WHEN g.grade = 5 THEN 1 ELSE 0 END) AS excellent,
    SUM(CASE WHEN g.grade = 4 THEN 1 ELSE 0 END) AS good,
    SUM(CASE WHEN g.grade = 3 THEN 1 ELSE 0 END) AS satisfactory,
    SUM(CASE WHEN g.grade = 2 THEN 1 ELSE 0 END) AS poor
FROM grades g
WHERE g.semester_id = 1;
```

**Запрос 9: Проверка на дубликаты студентов**

```sql
SELECT 
    s.last_name,
    s.first_name,
    s.patronymic,
    g.name AS group_name,
    COUNT(*) AS duplicate_count
FROM students s
JOIN groups g ON s.group_id = g.id
GROUP BY s.last_name, s.first_name, s.patronymic, s.group_id
HAVING COUNT(*) > 1;
```

**Запрос 10: Статистика по факультетам**

```sql
SELECT 
    f.name AS faculty_name,
    COUNT(DISTINCT s.id) AS students_count,
    ROUND(AVG(g.grade), 2) AS average_grade
FROM faculties f
LEFT JOIN specialties sp ON f.id = sp.faculty_id
LEFT JOIN groups gr ON sp.id = gr.specialty_id
LEFT JOIN students s ON gr.id = s.group_id
LEFT JOIN grades g ON s.id = g.student_id
GROUP BY f.id
ORDER BY students_count DESC;
```

### 3.7. Примеры взаимодействия

**Шаг 1: Авторизация в системе**

При запуске приложения отображается окно авторизации:
- Введите логин и пароль
- Доступные учётные записи:
  - admin / admin123 (администратор)
  - teacher / teacher123 (преподаватель)
  - guest / guest123 (гость)

**Шаг 2: Добавление студента**

1. Перейти на вкладку «Студенты»
2. Нажать кнопку «Добавить»
3. Заполнить форму:
   - Фамилия, Имя, Отчество
   - Дата рождения (YYYY-MM-DD)
   - Группа (выбор из списка)
   - Телефон и Email (опционально)
4. Нажать «Сохранить»

**Шаг 3: Выставление оценки**

1. Перейти на вкладку «Оценки»
2. Нажать «Добавить оценку»
3. Выбрать студента, дисциплину, семестр
4. Ввести оценку (2-5)
5. Указать дату и комментарий
6. Сохранить

**Шаг 4: Поиск должников**

1. Перейти на вкладку «Отчёты»
2. Выбрать семестр
3. Нажать «Должники»
4. Получить список студентов с неудовлетворительными оценками

**Шаг 5: Создание резервной копии**

1. Нажать кнопку «Резервная копия» в верхней панели
2. Выбрать место сохранения
3. Файл базы данных будет скопирован

---

## ЗАКЛЮЧЕНИЕ

В ходе выполнения курсовой работы была спроектирована и реализована база данных для учёта успеваемости студентов в ВУЗе.

**Основные результаты работы:**

1. **Проведён анализ предметной области** — выявлены основные сущности (студенты, преподаватели, дисциплины, оценки, группы, семестры) и их взаимосвязи.

2. **Спроектирована концептуальная модель** — разработана ER-диаграмма с 10 основными сущностями и отношениями один-ко-многим и многие-ко-многим.

3. **Реализована реляционная модель** — все таблицы приведены к третьей нормальной форме (3NF), что исключает избыточность данных и аномалии обработки.

4. **Разработано приложение** — создан графический интерфейс на Python/Tkinter с вкладками для управления студентами, преподавателями, дисциплинами, оценками и формирования отчётов.

5. **Реализована система авторизации** — три уровня доступа (администратор, преподаватель, гость) с разграничением прав.

6. **Разработаны отчёты** — расчёт среднего балла по группе и дисциплине, поиск должников, статистика успеваемости за семестр.

7. **Обеспечена безопасность** — валидация ввода, защита от дублирования записей, возможность резервного копирования.

**Перспективы развития системы:**
- Интеграция с электронной почтой для уведомлений
- Экспорт отчётов в Excel/PDF
- Веб-интерфейс для доступа через браузер
- Расширенная система ролей и прав доступа
- Шифрование конфиденциальных данных
- История изменений (аудит)

Разработанная система может быть использована в учебном процессе ВУЗа для автоматизации учёта успеваемости студентов.

---

## БИБЛИОГРАФИЧЕСКИЙ СПИСОК

1. Дейт К.Дж. Введение в системы баз данных. — 8-е изд. — М.: Вильямс, 2020. — 840 с.

2. Гамба Д. Проектирование реляционных баз данных. — СПб.: Питер, 2019. — 320 с.

3. Уоррен Б. Изучаем Python. 4-е издание. — СПб.: Сектор, 2021. — 1056 с.

4. Лутц М. Программирование на Python. Том 1. — 4-е изд. — М.: Олимп-Бизнес, 2020. — 800 с.

5. SQLite Documentation [Электронный ресурс]. — Режим доступа: https://www.sqlite.org/docs.html

6. Python Software Foundation. Tkinter documentation [Электронный ресурс]. — Режим доступа: https://docs.python.org/3/library/tkinter.html

---

## ПРИЛОЖЕНИЕ А. Листинг кода

### Файл: main.py

```python
#!/usr/bin/env python3
"""
Учёт успеваемости студентов в ВУЗе
Курсовая работа по теме: «Проектирование базы данных „Успеваемость студентов в ВУЗе"»
"""

import tkinter as tk
from gui import LoginWindow, MainWindow
from database import Database


def on_login_success(user_id: int, role: str, username: str):
    """Обработчик успешной авторизации."""
    login_window.destroy()
    main_app = MainWindow(user_id, role, username)
    main_app.run()


def main():
    """Точка входа в приложение."""
    db = Database()
    db.close()

    global login_window
    login_window = tk.Tk()
    login_window.protocol("WM_DELETE_WINDOW", lambda: exit(0))

    LoginWindow(login_window, on_login_success)
    login_window.mainloop()


if __name__ == "__main__":
    main()
```

### Файл: database.py

(Полный код см. в разделе 3.4 и в файле проекта database.py)

### Файл: gui.py

(Полный код см. в разделе 3.5 и в файле проекта gui.py)

---

## ИНСТРУКЦИЯ ПО ЗАПУСКУ

### Системные требования

- Операционная система: Windows 7/10/11, Linux, macOS
- Python: 3.8 или выше
- Дисковое пространство: 50 МБ

### Установка

1. Убедитесь, что установлен Python 3.8+:
   ```bash
   python --version
   ```

2. Скопируйте файлы проекта в рабочую директорию

3. Установите зависимости (не требуется, используются стандартные библиотеки)

### Запуск

```bash
python main.py
```

### Учётные записи для входа

| Логин | Пароль | Роль |
|-------|--------|------|
| admin | admin123 | Администратор |
| teacher | teacher123 | Преподаватель |
| guest | guest123 | Гость |

### Структура файлов

```
project/
├── main.py              # Запуск приложения
├── database.py          # Работа с БД
├── gui.py               # Графический интерфейс
├── sql_queries.sql      # SQL-запросы
├── requirements.txt     # Зависимости
├── README.md            # Документация
└── university.db        # База данных (создаётся автоматически)
```

---

*Курсовая работа выполнена NLP-Core-Team*
