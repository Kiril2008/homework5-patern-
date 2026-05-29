
from hm5.views import (
    index_view,
    list_articles_view,
    breaking_news_view,
    article_detail_view,
    create_article_view
)

from hm5.models import db


def run_portal():

    db.create(
        headline="Python 3.14 Released",
        content="Вийшла нова версія Python.",
        author="Admin",
        category="IT"
    )

    db.create(
        headline="Фінал NBA",
        content="Сьогодні великий матч.",
        author="Sport News",
        category="Спорт"
    )

    while True:

        index_view()

        choice = input("➤ Оберіть дію: ").strip()

        if choice == "1":

            list_articles_view()

            input("\nНатисніть Enter...")

        elif choice == "2":

            breaking_news_view()

            input("\nНатисніть Enter...")

        elif choice == "3":

            headline = input("Заголовок: ")
            content = input("Текст: ")
            author = input("Автор: ")
            category = input("Категорія: ")

            create_article_view({
                "headline": headline,
                "content": content,
                "author": author,
                "category": category
            })

            input("\nНатисніть Enter...")

        elif choice == "4":

            try:

                index = int(input("Індекс новини: "))

                article_detail_view(index)

            except ValueError:

                print("Введіть число")

            input("\nНатисніть Enter...")

        elif choice == "0":

            print("Вихід...")

            break

        else:

            print("Невірна команда")