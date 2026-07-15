from app.schemas.news_schema import Article
from app.schemas.boundled_schema import BoundledResponses
from app.core.config import BACKEND_ADDRESS, settings
import httpx
import asyncio

async def _call_api(client: httpx.AsyncClient, endpoint: str) -> httpx.Response | None:
    url = BACKEND_ADDRESS + endpoint
    response = await client.get(url, headers={'API_KEY': settings.api_key})
    try:
        response.raise_for_status()
        return response
    except httpx.HTTPStatusError as e:
        print(f'HTTPStatusError raised: {e.response.status_code}.')
        return None
    

async def _get_news(client: httpx.AsyncClient) -> list[Article]:
    response = await _call_api(client, '/api/news')
    
    if response is None:
        return []
    
    try:
        response_json: list[dict] = response.json()
        return [Article(**article) for article in response_json]
    except Exception:
        print('An exception occured while parsing news api response.')
        return []

async def _gather_api_respones() -> BoundledResponses:
    async with httpx.AsyncClient() as client:
        async with asyncio.TaskGroup() as tg:
            news_task = tg.create_task(_get_news(client))
    
    return BoundledResponses(
        news=news_task.result()
    )

def get_boundled_responses() -> BoundledResponses:
    return asyncio.run(_gather_api_respones())