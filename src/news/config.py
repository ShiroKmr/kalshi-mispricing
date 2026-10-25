import os
from dotenv import load_dotenv

load_dotenv()

guardianKey = os.getenv("GUARDIAN_NEWS_API")
NEWS_KEYWORDS = {"cpi": 
                ("inflation", "consumer prices", "cpi",
                "energy prices", "gasoline prices",
                "food prices", "housing costs", "shelter"
                ), "unemployment":
                ("unemployment", "jobless", "payrolls",
                "layoffs", "hiring", "labor market",
                "labour market", "employment", "job growth")}