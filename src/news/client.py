import httpx
import re
from src.news.config import guardianKey, NEWS_KEYWORDS
from time import sleep
from datetime import datetime, timezone

from src.news.newsStandard import Article

class NewsClient:
    def __init__(self):
        self.httpClient = httpx.Client(base_url="https://content.guardianapis.com", 
                                           params={"api-key": guardianKey},
                                           timeout=10.0)

        self.usPattern = re.compile(r"\bUS\b|\bU\.S\.|\bUnited States\b|"
                                    r"\bAmericans?\b|\bFederal Reserve\b|"
                                    r"\bBureau of Labor Statistics\b",
                                    flags=re.IGNORECASE)

    def isRelevant(self, article: Article, topic: str) -> bool:
        if not article.bodyText:
            return False

        # Only analyze the title and the first simbols of body for relevance
        preview = f"{article.title} {article.bodyText[:1500]}".lower()

        relevantRegion = bool(self.usPattern.search(preview))

        relevantTopic = any(
            keyword in preview
            for keyword in NEWS_KEYWORDS[topic]
        )

        return relevantRegion and relevantTopic
             

    def getArticles(self, q: str, fromDate: str, toDate: str, maxPages: int | None, pageSize: int, topic: str) -> list[Article]:
        # The guardian states that the limit for the page size is 50 for free use
        if (pageSize <= 0) or (pageSize > 50):
             raise ValueError("Page number should be between 1 and 50.")

        if maxPages is not None and maxPages <= 0:
             raise ValueError("maxPages should be positive.")

        articles = []
        page=1

        while True:
            response = self.httpClient.get("/search", 
                                        params={"q": q, 
                                                "from-date": fromDate,
                                                "to-date": toDate,
                                                "show-fields": "bodyText",
                                                "page-size": pageSize,
                                                "page": page,
                                                "order-by": "newest"})
            response.raise_for_status()
            articleData = response.json()["response"]

            for data in articleData["results"]:
                article = Article.model_validate(data)
                if self.isRelevant(article, topic):
                    articles.append(article)

            if page >= articleData["pages"]:
                break

            if maxPages is not None and page >= maxPages:
                break

            page += 1
            sleep(1.1)

        return articles

    def getArticlesTopics(self, fromDate: str):
        topics = NEWS_KEYWORDS.keys()
        articles = []

        for topic in topics:
            for word in NEWS_KEYWORDS[topic]:
                data = self.getArticles(q=word, 
                                        fromDate=fromDate, 
                                        toDate=datetime.now(timezone.utc).date().isoformat(),
                                        maxPages=2,
                                        pageSize=50,
                                        topic=topic)
                articles.extend(data)
                sleep(1.1)

        return articles

    def close(self) -> None:
        self.httpClient.close()