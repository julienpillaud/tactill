import httpx2
import pytest

from tactill import Article, AsyncTactillClient, TactillClient
from tactill.entities.response import TactillResponse
from tactill.exceptions import (
    TactillRejectedError,
    TactillUnavailableError,
    TactillUnexpectedResponseError,
)
from tests.server import FakeTactill


def test_rejected(
    server: FakeTactill,
    client: TactillClient,
    article: Article,
    rejected_response: TactillResponse,
) -> None:
    server.respond(rejected_response, status_code=httpx2.codes.BAD_REQUEST)

    with pytest.raises(TactillRejectedError) as error:
        client.articles.get(article_id=article.id)

    assert error.value.status_code == httpx2.codes.BAD_REQUEST


def test_server_error(
    server: FakeTactill,
    client: TactillClient,
    article: Article,
) -> None:
    server.respond({}, status_code=httpx2.codes.INTERNAL_SERVER_ERROR)

    with pytest.raises(TactillUnavailableError):
        client.articles.get(article_id=article.id)


def test_network_error(
    server: FakeTactill,
    client: TactillClient,
    article: Article,
) -> None:
    server.disconnect()

    with pytest.raises(TactillUnavailableError):
        client.articles.get(article_id=article.id)


def test_unexpected_response(
    server: FakeTactill,
    client: TactillClient,
    article: Article,
) -> None:
    server.respond({"name": article.name})

    with pytest.raises(TactillUnexpectedResponseError):
        client.articles.get(article_id=article.id)


@pytest.mark.anyio
async def test_async_rejected(
    server: FakeTactill,
    aclient: AsyncTactillClient,
    article: Article,
    rejected_response: TactillResponse,
) -> None:
    server.respond(rejected_response, status_code=httpx2.codes.BAD_REQUEST)

    with pytest.raises(TactillRejectedError) as error:
        await aclient.articles.get(article_id=article.id)

    assert error.value.status_code == httpx2.codes.BAD_REQUEST


@pytest.mark.anyio
async def test_async_server_error(
    server: FakeTactill,
    aclient: AsyncTactillClient,
    article: Article,
) -> None:
    server.respond({}, status_code=httpx2.codes.INTERNAL_SERVER_ERROR)

    with pytest.raises(TactillUnavailableError):
        await aclient.articles.get(article_id=article.id)


@pytest.mark.anyio
async def test_async_network_error(
    server: FakeTactill,
    aclient: AsyncTactillClient,
    article: Article,
) -> None:
    server.disconnect()

    with pytest.raises(TactillUnavailableError):
        await aclient.articles.get(article_id=article.id)


@pytest.mark.anyio
async def test_async_unexpected_response(
    server: FakeTactill,
    aclient: AsyncTactillClient,
    article: Article,
) -> None:
    server.respond({"name": article.name})

    with pytest.raises(TactillUnexpectedResponseError):
        await aclient.articles.get(article_id=article.id)
