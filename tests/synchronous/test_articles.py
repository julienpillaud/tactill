from tactill import Article, ArticleCreate, ArticleUpdate, TactillClient
from tactill.entities.response import TactillResponse
from tests.server import FakeTactill


def test_get_all(
    server: FakeTactill,
    client: TactillClient,
    article: Article,
) -> None:
    server.respond([article])

    results = client.articles.get_all()

    assert results == [article]


def test_get_by_category(
    server: FakeTactill,
    client: TactillClient,
    article: Article,
) -> None:
    server.respond([article])

    results = client.articles.get_by_category(category_id=article.category_id)

    assert results == [article]


def test_get_by_category_in_stock(
    server: FakeTactill,
    client: TactillClient,
    article: Article,
) -> None:
    out_of_stock = article.model_copy(
        update={"id": "61b2c3d4e5f6a7b8c9d0e1f3", "stock_quantity": 0}
    )
    server.respond([article, out_of_stock])

    results = client.articles.get_by_category(
        category_id=article.category_id,
        in_stock=True,
    )

    assert results == [article]


def test_get(
    server: FakeTactill,
    client: TactillClient,
    article: Article,
) -> None:
    server.respond(article)

    result = client.articles.get(article_id=article.id)

    assert result == article


def test_create(
    server: FakeTactill,
    client: TactillClient,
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

    result = client.articles.create(data=data)

    assert result == article


def test_update(
    server: FakeTactill,
    client: TactillClient,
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

    result = client.articles.update(article_id=article.id, data=data)

    assert result == update_response


def test_delete(
    server: FakeTactill,
    client: TactillClient,
    article: Article,
    delete_response: TactillResponse,
) -> None:
    server.respond(delete_response)

    result = client.articles.delete(article_id=article.id)

    assert result == delete_response
