# 🚀 Інструкції для розміщення на GitHub

## Крок 1: Ініціалізація Git репозиторію

```bash
# Перейдіть в папку проєкту
cd D:\Python\PythonHomeWork_1\HomeWork_7

# Ініціалізуйте Git
git init

# Додайте всі файли
git add .

# Створіть перший коміт
git commit -m "Initial commit: Task Planner Django App"
```

## Крок 2: Створення репозиторію на GitHub

1. Відкрийте https://github.com
2. Натисніть кнопку "New" або "+" → "New repository"
3. Введіть назву репозиторію: `django-task-planner` або `HomeWork_7_Task_Planner`
4. Оберіть публічний або приватний репозиторій
5. НЕ додавайте README.md, .gitignore або ліцензію (вони вже є в проєкті)
6. Натисніть "Create repository"

## Крок 3: Підключення та завантаження

```bash
# Додайте віддалений репозиторій (замініть USERNAME на ваш GitHub username)
git remote add origin https://github.com/USERNAME/django-task-planner.git

# Перейменуйте гілку на main (якщо потрібно)
git branch -M main

# Завантажте код на GitHub
git push -u origin main
```

## Крок 4: Додайте скріншоти

```bash
# Створіть папку для скріншотів
mkdir screenshots

# Покладіть туди ваші скріншоти
# Потім додайте їх до Git

git add screenshots/
git commit -m "Add screenshots of the application"
git push
```

## Крок 5: Оновіть README.md (опціонально)

Додайте скріншоти в README.md:

```markdown
## 📸 Скріншоти

### Головна сторінка зі списком завдань
![Task List](screenshots/screenshot_task_list.png)

### Порожній список
![Empty List](screenshots/screenshot_empty_list.png)
```

Потім:

```bash
git add README.md
git commit -m "Update README with screenshots"
git push
```

## Посилання на репозиторій

Ваше посилання буде виглядати так:
```
https://github.com/USERNAME/django-task-planner
```

Замініть `USERNAME` на ваше ім'я користувача GitHub.

## Альтернатива: GitHub Desktop

Якщо ви віддаєте перевагу графічному інтерфейсу:

1. Завантажте GitHub Desktop: https://desktop.github.com/
2. Встановіть та увійдіть в обліковий запис
3. Натисніть "File" → "Add Local Repository"
4. Виберіть папку `D:\Python\PythonHomeWork_1\HomeWork_7`
5. Натисніть "Publish repository"
6. Введіть назву та опис
7. Натисніть "Publish Repository"

## Корисні команди Git

```bash
# Переглянути статус
git status

# Переглянути історію
git log --oneline

# Додати нові зміни
git add .
git commit -m "Опис змін"
git push

# Переглянути віддалені репозиторії
git remote -v
```
