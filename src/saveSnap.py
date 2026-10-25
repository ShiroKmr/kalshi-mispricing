from src.kalshi.client import KalshiClient
from src.news.client import NewsClient
from src.database.snapshot import saveSnapshot
from src.database.database import createKalshiData, createNewsData

createKalshiData()
createNewsData()

kalshiClient = KalshiClient()
newsClient = NewsClient()

#Change to the current date every day. Assuming that there was a previous call with the articles from 01.10.2026
fromDate = "2026-10-25"

markets = kalshiClient.getEconomicMarkets()
articles = newsClient.getArticlesTopics(fromDate)
saveSnapshot(markets, articles)
kalshiClient.close()
newsClient.close()