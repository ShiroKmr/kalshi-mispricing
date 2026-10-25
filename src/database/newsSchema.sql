CREATE TABLE IF NOT EXISTS NewsArticles (
    articleId TEXT PRIMARY KEY,
    publishedAt TEXT NOT NULL,
    title TEXT NOT NULL,
    content TEXT,
    url TEXT NOT NULL,
    fetchedAt TEXT NOT NULL DEFAULT (
        strftime('%Y-%m-%dT%H:%M:%fZ', 'now')
    )
);

CREATE INDEX IF NOT EXISTS idxNewsArticlesPublishedAt
ON NewsArticles(publishedAt);

