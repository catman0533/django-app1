# blogapp/management/commands/fill_blog.py

import random
from django.core.management.base import BaseCommand
from django.utils import timezone
from blogapp.models import Author, Category, Tag, Article


class Command(BaseCommand):
    help = "Заполнение базы данных тестовыми данными для блога"

    def handle(self, *args, **options):
        self.stdout.write("Удаление старых данных блога...")
        # Очищаем старые данные, чтобы они не дублировались при повторных запусках
        Article.objects.all().delete()
        Author.objects.all().delete()
        Category.objects.all().delete()
        Tag.objects.all().delete()

        self.stdout.write("Создание авторов...")
        authors_data = [
            {"name": "Иванов Иван", "bio": "Профессиональный веб-разработчик на Django с 5-летним стажем."},
            {"name": "Петров Петр", "bio": "Специалист по базам данных, оптимизации запросов и системному анализу."},
            {"name": "Сидорова Анна",
             "bio": "Фронтенд-разработчик, увлекается UI/UX дизайном и технологиями веб-вёрстки."},
        ]
        authors = [Author.objects.create(**data) for data in authors_data]

        self.stdout.write("Создание категорий...")
        categories_names = ["Веб-разработка", "Базы данных", "Дизайн", "Карьера"]
        categories = [Category.objects.create(name=name) for name in categories_names]

        self.stdout.write("Создание тегов...")
        tags_names = ["Django", "Python", "SQL", "HTML", "CSS", "Оптимизация", "Советы"]
        tags = [Tag.objects.create(name=name) for name in tags_names]

        self.stdout.write("Создание статей...")
        titles = [
            "Оптимизация ORM запросов в Django",
            "Как правильно проектировать индексы в базах данных",
            "Тренды в веб-дизайне на 2026 год",
            "Как успешно пройти собеседование на позицию Python Developer",
            "Основы работы с prefetch_related и select_related",
        ]

        for i, title in enumerate(titles):
            article = Article.objects.create(
                title=title,
                content=f"Это детальное текстовое содержимое для статьи под названием '{title}'. "
                        f"Здесь находится много полезной информации, которую мы скрываем при первичном "
                        f"запросе списка статей с помощью метода defer.",
                pub_date=timezone.now() - timezone.timedelta(days=i),
                author=random.choice(authors),
                category=random.choice(categories),
            )

            # Назначаем от 2 до 4 случайных тегов для статьи
            random_tags = random.sample(tags, k=random.randint(2, 4))
            article.tags.set(random_tags)

        self.stdout.write(self.style.SUCCESS("База данных успешно заполнена тестовыми данными!"))
