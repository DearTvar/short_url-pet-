from httpx import AsyncClient


async def test_generate_code(ac: AsyncClient):
    post_result = await ac.post("/short_url", json={"long_url": "https://my-site.com"})
    assert post_result.status_code == 200

async def test_redirect_to_url(ac: AsyncClient):
    # 1. Создаём короткий URL
    post_result = await ac.post("/short_url", json={"long_url": "https://example.com"})
    assert post_result.status_code == 200
    short_code = post_result.json()["data"]
    
    # 2. GET /{code} 
    get_result = await ac.get(f"/{short_code}", follow_redirects=False)
    assert get_result.status_code == 302
    assert get_result.headers["location"] == "https://example.com"