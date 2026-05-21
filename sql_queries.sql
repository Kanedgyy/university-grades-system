-- ============================================================================
-- SQL-запросы для базы данных «Успеваемость студентов в ВУЗе»
-- Курсовая работа: Проектирование базы данных
-- ============================================================================

-- ----------------------------------------------------------------------------
-- ЗАПРОС 1: Получение списка всех студентов с информацией о группе и факультете
-- ----------------------------------------------------------------------------
SELECT 
    s.id,
    s.last_name || ' ' || s.first_name || ' ' || s.patronymic AS full_name,
    s.birth_date,
    g.name AS group_name,
    sp.name AS specialty_name,
    f.name AS faculty_name,
    s.phone,
    s.email
FROM students s
LEFT JOIN groups g ON s.group_id = g.id
LEFT JOIN specialties sp ON g.specialty_id = sp.id
LEFT JOIN faculties f ON sp.faculty_id = f.id
ORDER BY f.name, g.name, s.last_name;

-- ----------------------------------------------------------------------------
-- ЗАПРОС 2: Поиск студентов по ФИО (частичное совпадение)
-- ----------------------------------------------------------------------------
SELECT 
    s.id,
    s.last_name || ' ' || s.first_name || ' ' || s.patronymic AS full_name,
    g.name AS group_name
FROM students s
JOIN groups g ON s.group_id = g.id
WHERE 
    s.last_name LIKE '%Иванов%' 
    OR s.first_name LIKE '%Иван%'
    OR s.patronymic LIKE '%Иванович%'
ORDER BY s.last_name;

-- ----------------------------------------------------------------------------
-- ЗАПРОС 3: Получение всех оценок конкретного студента
-- ----------------------------------------------------------------------------
SELECT 
    g.id,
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

-- ----------------------------------------------------------------------------
-- ЗАПРОС 4: Расчёт среднего балла студента
-- ----------------------------------------------------------------------------
SELECT 
    s.last_name || ' ' || s.first_name || ' ' || s.patronymic AS student_name,
    g.group_id,
    gr.name AS group_name,
    ROUND(AVG(g.grade), 2) AS average_grade,
    COUNT(g.id) AS grades_count
FROM students s
JOIN groups gr ON s.group_id = gr.id
JOIN grades g ON s.id = g.student_id
WHERE s.id = 1
GROUP BY s.id;

-- ----------------------------------------------------------------------------
-- ЗАПРОС 5: Расчёт средней успеваемости по группе
-- ----------------------------------------------------------------------------
SELECT 
    gr.name AS group_name,
    f.name AS faculty_name,
    COUNT(DISTINCT s.id) AS students_count,
    ROUND(AVG(g.grade), 2) AS average_grade,
    SUM(CASE WHEN g.grade = 5 THEN 1 ELSE 0 END) AS excellent,
    SUM(CASE WHEN g.grade = 4 THEN 1 ELSE 0 END) AS good,
    SUM(CASE WHEN g.grade = 3 THEN 1 ELSE 0 END) AS satisfactory,
    SUM(CASE WHEN g.grade = 2 THEN 1 ELSE 0 END) AS poor
FROM groups gr
LEFT JOIN students s ON gr.id = s.group_id
LEFT JOIN grades g ON s.id = g.student_id
LEFT JOIN specialties sp ON gr.specialty_id = sp.id
LEFT JOIN faculties f ON sp.faculty_id = f.id
GROUP BY gr.id
ORDER BY average_grade DESC;

-- ----------------------------------------------------------------------------
-- ЗАПРОС 6: Расчёт средней успеваемости по дисциплине
-- ----------------------------------------------------------------------------
SELECT 
    d.name AS discipline_name,
    d.code,
    d.credits,
    COUNT(DISTINCT g.student_id) AS students_count,
    ROUND(AVG(g.grade), 2) AS average_grade,
    SUM(CASE WHEN g.grade = 5 THEN 1 ELSE 0 END) AS excellent,
    SUM(CASE WHEN g.grade = 4 THEN 1 ELSE 0 END) AS good,
    SUM(CASE WHEN g.grade = 3 THEN 1 ELSE 0 END) AS satisfactory,
    SUM(CASE WHEN g.grade = 2 THEN 1 ELSE 0 END) AS poor
FROM disciplines d
LEFT JOIN grades g ON d.id = g.discipline_id
GROUP BY d.id
ORDER BY average_grade DESC;

-- ----------------------------------------------------------------------------
-- ЗАПРОС 7: Поиск должников (студенты с оценкой 2)
-- ----------------------------------------------------------------------------
SELECT DISTINCT
    s.id,
    s.last_name || ' ' || s.first_name || ' ' || s.patronymic AS student_name,
    gr.name AS group_name,
    COUNT(g2.id) AS debt_count,
    GROUP_CONCAT(DISTINCT d.name) AS debt_disciplines
FROM students s
JOIN groups gr ON s.group_id = gr.id
JOIN grades g2 ON s.id = g2.student_id
JOIN disciplines d ON g2.discipline_id = d.id
WHERE g2.grade = 2
GROUP BY s.id
ORDER BY gr.name, s.last_name;

-- ----------------------------------------------------------------------------
-- ЗАПРОС 8: Отчёт по успеваемости за семестр
-- ----------------------------------------------------------------------------
SELECT 
    sem.name AS semester_name,
    COUNT(DISTINCT g.student_id) AS students_with_grades,
    COUNT(g.id) AS total_grades,
    ROUND(AVG(g.grade), 2) AS average_grade,
    SUM(CASE WHEN g.grade = 5 THEN 1 ELSE 0 END) AS excellent_count,
    SUM(CASE WHEN g.grade = 4 THEN 1 ELSE 0 END) AS good_count,
    SUM(CASE WHEN g.grade = 3 THEN 1 ELSE 0 END) AS satisfactory_count,
    SUM(CASE WHEN g.grade = 2 THEN 1 ELSE 0 END) AS poor_count,
    ROUND(
        (SUM(CASE WHEN g.grade >= 4 THEN 1 ELSE 0 END) * 100.0 / COUNT(g.id)), 
        2
    ) AS quality_percentage
FROM semesters sem
LEFT JOIN grades g ON sem.id = g.semester_id
WHERE sem.id = 1
GROUP BY sem.id;

-- ----------------------------------------------------------------------------
-- ЗАПРОС 9: Проверка на дубликаты студентов (одинаковые ФИО в одной группе)
-- ----------------------------------------------------------------------------
SELECT 
    s.last_name,
    s.first_name,
    s.patronymic,
    g.name AS group_name,
    COUNT(*) AS duplicate_count,
    GROUP_CONCAT(s.id) AS student_ids
FROM students s
JOIN groups g ON s.group_id = g.id
GROUP BY s.last_name, s.first_name, s.patronymic, s.group_id
HAVING COUNT(*) > 1;

-- ----------------------------------------------------------------------------
-- ЗАПРОС 10: История оценок студента по семестрам
-- ----------------------------------------------------------------------------
SELECT 
    sem.name AS semester_name,
    sem.year_start,
    d.name AS discipline_name,
    g.grade,
    g.date_eval,
    g.comment
FROM grades g
JOIN semesters sem ON g.semester_id = sem.id
JOIN disciplines d ON g.discipline_id = d.id
WHERE g.student_id = 1
ORDER BY sem.year_start, sem.name, g.date_eval;

-- ----------------------------------------------------------------------------
-- ЗАПРОС 11: Студенты без оценок (не приступали к сдаче)
-- ----------------------------------------------------------------------------
SELECT 
    s.id,
    s.last_name || ' ' || s.first_name || ' ' || s.patronymic AS student_name,
    gr.name AS group_name
FROM students s
JOIN groups gr ON s.group_id = gr.id
LEFT JOIN grades g ON s.id = g.student_id
WHERE g.id IS NULL
ORDER BY gr.name, s.last_name;

-- ----------------------------------------------------------------------------
-- ЗАПРОС 12: Распределение оценок по шкале качества
-- ----------------------------------------------------------------------------
SELECT 
    CASE 
        WHEN g.grade = 5 THEN 'Отлично'
        WHEN g.grade = 4 THEN 'Хорошо'
        WHEN g.grade = 3 THEN 'Удовлетворительно'
        WHEN g.grade = 2 THEN 'Неудовлетворительно'
    END AS grade_text,
    COUNT(*) AS count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM grades), 2) AS percentage
FROM grades g
GROUP BY g.grade
ORDER BY g.grade DESC;

-- ----------------------------------------------------------------------------
-- ЗАПРОС 13: Преподаватели и их дисциплины
-- ----------------------------------------------------------------------------
SELECT 
    t.last_name || ' ' || t.first_name || ' ' || t.patronymic AS teacher_name,
    t.position,
    d.name AS discipline_name,
    d.code,
    d.credits
FROM teachers t
JOIN discipline_teachers dt ON t.id = dt.teacher_id
JOIN disciplines d ON dt.discipline_id = d.id
ORDER BY t.last_name, d.name;

-- ----------------------------------------------------------------------------
-- ЗАПРОС 14: Топ студентов по среднему баллу в группе
-- ----------------------------------------------------------------------------
SELECT 
    s.id,
    s.last_name || ' ' || s.first_name || ' ' || s.patronymic AS student_name,
    gr.name AS group_name,
    ROUND(AVG(g.grade), 2) AS average_grade,
    COUNT(g.id) AS exams_count
FROM students s
JOIN groups gr ON s.group_id = gr.id
JOIN grades g ON s.id = g.student_id
WHERE gr.id = 1
GROUP BY s.id
ORDER BY average_grade DESC
LIMIT 10;

-- ----------------------------------------------------------------------------
-- ЗАПРОС 15: Статистика по факультетам
-- ----------------------------------------------------------------------------
SELECT 
    f.name AS faculty_name,
    f.dean,
    COUNT(DISTINCT sp.id) AS specialties_count,
    COUNT(DISTINCT gr.id) AS groups_count,
    COUNT(DISTINCT s.id) AS students_count,
    COUNT(DISTINCT t.id) AS teachers_count,
    ROUND(AVG(g.grade), 2) AS average_grade
FROM faculties f
LEFT JOIN specialties sp ON f.id = sp.faculty_id
LEFT JOIN groups gr ON sp.id = gr.specialty_id
LEFT JOIN students s ON gr.id = s.group_id
LEFT JOIN grades g ON s.id = g.student_id
LEFT JOIN teachers t ON 1=1
GROUP BY f.id
ORDER BY students_count DESC;


-- ============================================================================
-- ПРИМЕРЫ ВЫПОЛНЕНИЯ ЗАПРОСОВ
-- ============================================================================

-- Пример 1: Подключиться к БД и выполнить запрос
-- python3
-- >>> import sqlite3
-- >>> conn = sqlite3.connect('university.db')
-- >>> cursor = conn.cursor()
-- >>> cursor.execute("SELECT * FROM students LIMIT 5")
-- >>> print(cursor.fetchall())

-- Пример 2: Вставка нового студента
-- INSERT INTO students (last_name, first_name, patronymic, birth_date, group_id)
-- VALUES ('Смирнова', 'Мария', 'Алексеевна', '2003-03-15', 1);

-- Пример 3: Выставление оценки
-- INSERT INTO grades (student_id, discipline_id, semester_id, grade, date_eval)
-- VALUES (1, 1, 1, 5, '2024-12-15');

-- Пример 4: Обновление оценки
-- UPDATE grades SET grade = 5, comment = 'Отлично!' WHERE id = 1;

-- Пример 5: Удаление оценки
-- DELETE FROM grades WHERE id = 1;
