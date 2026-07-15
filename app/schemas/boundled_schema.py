from dataclasses import dataclass
from app.schemas.news_schema import Article

@dataclass
class BoundledResponses:
    news: list[Article]