from datetime import datetime, timedelta


class NewsArticle:
    

    def __init__(self, headline, content, author, category="Загальне"):
        self.headline = headline
        self.content = content
        self.author = author
        self.category = category
        self.created_at = datetime.now()
        self.likes = 0
        self.comments = []

    def is_breaking_news(self):
        return datetime.now() - self.created_at < timedelta(hours=2)

    def add_like(self):
        self.likes += 1

    def add_comment(self, author, text):

        self.comments.append({
            "author": author,
            "text": text,
            "created_at": datetime.now()
        })


class NewsManager:
    

    def __init__(self):
        self._articles = []

    def create(self, **kwargs):

        article = NewsArticle(**kwargs)

        self._articles.append(article)

        return article

    def all(self):
        return self._articles

    def filter_by_category(self, category):

        return [
            article for article in self._articles
            if article.category.lower() == category.lower()
        ]

    def get_breaking_news(self):

        return [
            article for article in self._articles
            if article.is_breaking_news()
        ]


db = NewsManager()