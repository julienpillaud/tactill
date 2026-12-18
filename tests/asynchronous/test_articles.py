import pytest

from tactill import Article, ArticleCreate, ArticleUpdate, AsyncTactillClient
from tactill.entities.response import TactillResponse
from tests.server import FakeTactill


@pytest.mark.anyio
async def test_get_all(
    server: FakeTactill,
    aclient: AsyncTactillClient,
    article: Article,
) -> None:
    server.respond([article])

    results = await aclient.articles.get_all()

    assert results == [article]


@pytest.mark.anyio
async def test_get_by_category(
    server: FakeTactill,
    aclient: AsyncTactillClient,
    article: Article,
) -> None:
    server.respond([article])

    results = await aclient.articles.get_by_category(category_id=article.category_id)

    assert results == [article]


@pytest.mark.anyio
async def test_get_by_category_in_stock(
    server: FakeTactill,
    aclient: AsyncTactillClient,
    article: Article,
) -> None:
    out_of_stock = article.model_copy(
        update={"id": "61b2c3d4e5f6a7b8c9d0e1f3", "stock_quantity": 0}
    )
    server.respond([article, out_of_stock])

    results = await aclient.articles.get_by_category(
        category_id=article.category_id,
        in_stock=True,
    )

    assert results == [article]


@pytest.mark.anyio
async def test_get(
    server: FakeTactill,
    aclient: AsyncTactillClient,
    article: Article,
) -> None:
    server.respond(article)

    result = await aclient.articles.get(article_id=article.id)

    assert result == article


@pytest.mark.anyio
async def test_create(
    server: FakeTactill,
    aclient: AsyncTactillClient,
    article: Article,
) -> None:
    server.respond(article)
    data = ArticleCreate(
        category_id=article.category_id,
        taxes=article.taxes,
        name=article.name,
        icon_text=article.icon_text,
        color=article.color,
        full_price=34.9,
    )

    result = await aclient.articles.create(data=data)

    assert result == article


@pytest.mark.anyio
async def test_update(
    server: FakeTactill,
    aclient: AsyncTactillClient,
    article: Article,
    update_response: TactillResponse,
) -> None:
    server.respond(update_response)
    data = ArticleUpdate(
        category_id=article.category_id,
        taxes=article.taxes,
        color=article.color,
        full_price=39.9,
    )

    result = await aclient.articles.update(article_id=article.id, data=data)

    assert result == update_response


@pytest.mark.anyio
async def test_delete(
    server: FakeTactill,
    aclient: AsyncTactillClient,
    article: Article,
    delete_response: TactillResponse,
) -> None:
    server.respond(delete_response)

    result = await aclient.articles.delete(article_id=article.id)

    assert result == delete_response
