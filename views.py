from hm5.models import db
from hm5.templates import (
    header_template,
    menu_template,
    article_list_template,
    article_detail_template
)


def index_view():

    print(header_template())
    print(menu_template())


def list_articles_view():

    articles = db.all()

    result = article_list_template(
        articles,
        title="Всі новини"
    )

    print(result)


def breaking_news_view():

    articles = db.get_breaking_news()

    result = article_list_template(
        articles,
        title="Термінові новини"
    )

    print(result)


def article_detail_view(index):

    articles = db.all()

    if index < 0 or index >= len(articles):
        print("Новину не знайдено")
        return

    article = articles[index]

    print(article_detail_template(article))

    action = input(
        "\n1 - Лайк\n"
        "2 - Додати коментар\n"
        "0 - Назад\n"
        "➤ "
    )

    if action == "1":

        article.add_like()

        print("Лайк додано!")

    elif action == "2":

        author = input("Ваше ім'я: ")
        text = input("Коментар: ")

        article.add_comment(author, text)

        print("Коментар додано!")


def create_article_view(data):

    article = db.create(**data)

    print(f"Новину '{article.headline}' створено!")