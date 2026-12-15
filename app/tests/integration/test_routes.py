from httpx import AsyncClient


async def test_health(client: AsyncClient) -> bool:
    response = await client.get("/health/")
    return response.status_code == 200
