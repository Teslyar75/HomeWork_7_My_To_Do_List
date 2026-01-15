from django.core.management.base import BaseCommand
from planner.models import Task
from datetime import time


class Command(BaseCommand):
    help = 'Завантажує тестові завдання в базу даних'

    def handle(self, *args, **options):
        # Видаляємо старі завдання
        Task.objects.all().delete()
        
        # Створюємо тестові завдання
        sample_tasks = [
            {
                'title': 'Ранкова зарядка',
                'time': time(7, 0),
                'completed': True,
                'category': 'health'
            },
            {
                'title': 'Сніданок',
                'time': time(8, 0),
                'completed': True,
                'category': 'health'
            },
            {
                'title': 'Перевірити електронну пошту',
                'time': time(9, 0),
                'completed': True,
                'category': 'work'
            },
            {
                'title': 'Зустріч з командою',
                'time': time(10, 0),
                'completed': False,
                'category': 'work'
            },
            {
                'title': 'Робота над проєктом Django',
                'time': time(11, 0),
                'completed': False,
                'category': 'work'
            },
            {
                'title': 'Обід',
                'time': time(13, 0),
                'completed': False,
                'category': 'health'
            },
            {
                'title': 'Купити продукти',
                'time': time(17, 0),
                'completed': False,
                'category': 'personal'
            },
            {
                'title': 'Спортзал',
                'time': time(18, 30),
                'completed': False,
                'category': 'health'
            },
            {
                'title': 'Вечеря',
                'time': time(19, 30),
                'completed': False,
                'category': 'health'
            },
            {
                'title': 'Подзвонити батькам',
                'time': time(20, 0),
                'completed': False,
                'category': 'family'
            },
            {
                'title': 'Читання книги',
                'time': time(21, 0),
                'completed': False,
                'category': 'personal'
            },
        ]
        
        created_count = 0
        for task_data in sample_tasks:
            Task.objects.create(**task_data)
            created_count += 1
        
        self.stdout.write(
            self.style.SUCCESS(
                f'Успішно створено {created_count} тестових завдань!'
            )
        )
