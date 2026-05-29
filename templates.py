def header_template():

    return (
        "=" * 50
        + "\n"
        + "📰 СУПЕР НОВИНИ 📰".center(50)
        + "\n"
        + "=" * 50
    )


def menu_template():

    return """
1. Показати всі новини
2. Термінові новини
3. Створити новину
4. Детальна інформація про новину
0. Вихід
"""


def article_list_template(articles, title="Новини"):

    result = f"\n===== {title} =====\n"

    if not articles:
        return result + "Новин немає.\n"

    for index, article in enumerate(articles):

        breaking = "🔥 " if article.is_breaking_news() else ""

        result += (
            f"{index}. {breaking}{article.headline}\n"
            f"   Автор: {article.author}\n"
            f"   Категорія: {article.category}\n"
            f"   Лайки: {article.likes}\n\n"
        )

    return result


def article_detail_template(article):

    result = (
        f"\n===== {article.headline} =====\n"
        f"Автор: {article.author}\n"
        f"Категорія: {article.category}\n"
        f"Дата: {article.created_at.strftime('%d.%m.%Y %H:%M')}\n"
        f"Лайки: {article.likes}\n\n"
        f"{article.content}\n\n"
        f"-----  -----\n"
    )

    if not article.comments:
        result += "Коментарів немає.\n"

    else:

        for comment in article.comments:

            result += (
                f"{comment['author']}: "
                f"{comment['text']}\n"
            )

    return result