import datetime
from collections.abc import AsyncIterator, Iterator

import httpx2
import pytest

from tactill import (
    Article,
    AsyncTactillClient,
    Category,
    TactillClient,
    TactillColor,
    Tax,
)
from tactill.entities.movement import (
    ArticleMovement,
    Movement,
    MovementMotive,
    MovementState,
    MovementType,
)
from tactill.entities.response import TactillResponse
from tactill.types import JsonValue
from tests.server import FakeTactill

API_KEY = "fake-api-key"


@pytest.fixture(scope="session")
def anyio_backend() -> str:
    return "asyncio"


@pytest.fixture
def account() -> JsonValue:
    return {
        "nodes": ["5f1a2b3c4d5e6f7a8b9c0d1e"],
        "companies": ["5f1a2b3c4d5e6f7a8b9c0d2f"],
        "shops": ["5f1a2b3c4d5e6f7a8b9c0d3a"],
    }


@pytest.fixture
def category() -> Category:
    return Category(
        _id="60a1b2c3d4e5f6a7b8c9d0e1",
        deprecated=False,
        created_at=datetime.datetime(2023, 6, 1, 8, 0, tzinfo=datetime.UTC),
        updated_at=datetime.datetime(2024, 1, 15, 10, 30, tzinfo=datetime.UTC),
        name="RHUM",
        icon_text="RHUM",
        color=TactillColor.ORANGE,
    )


@pytest.fixture
def tax() -> Tax:
    return Tax(
        _id="60a1b2c3d4e5f6a7b8c9d0f2",
        deprecated=False,
        created_at=datetime.datetime(2023, 6, 1, 8, 0, tzinfo=datetime.UTC),
        updated_at=datetime.datetime(2023, 6, 1, 8, 0, tzinfo=datetime.UTC),
        name="TVA 20%",
        rate=20,
    )


@pytest.fixture
def article(category: Category, tax: Tax) -> Article:
    return Article(
        _id="61b2c3d4e5f6a7b8c9d0e1f2",
        deprecated=False,
        created_at=datetime.datetime(2024, 3, 12, 9, 41, tzinfo=datetime.UTC),
        updated_at=datetime.datetime(2025, 11, 4, 16, 2, tzinfo=datetime.UTC),
        category_id=category.id,
        taxes=[tax.id],
        name="RHUM AMBRÉ 70CL",
        icon_text="RHAM",
        color=TactillColor.YELLOW,
        barcode="3760000000017",
        in_stock=True,
        reference="RH-001",
        full_price=34.9,
        stock_quantity=12,
    )


@pytest.fixture
def movement(article: Article, category: Category) -> Movement:
    return Movement(
        _id="62c3d4e5f6a7b8c9d0e1f2a3",
        deprecated=False,
        created_at=datetime.datetime(2025, 11, 4, 16, 2, tzinfo=datetime.UTC),
        updated_at=datetime.datetime(2025, 11, 4, 16, 2, tzinfo=datetime.UTC),
        number=42,
        type=MovementType.IN,
        state=MovementState.DONE,
        motive=MovementMotive.UNDEFINED,
        movements=[
            ArticleMovement(
                article_id=article.id,
                article_name=article.name,
                category_name=category.name,
                state=MovementState.DONE,
                units=6,
                done_on=datetime.datetime(2025, 11, 4, 16, 2, tzinfo=datetime.UTC),
            )
        ],
    )


@pytest.fixture
def update_response() -> TactillResponse:
    return TactillResponse(
        statusCode=httpx2.codes.OK,
        error="",
        message="Updated",
    )


@pytest.fixture
def delete_response() -> TactillResponse:
    return TactillResponse(
        statusCode=httpx2.codes.OK,
        error="",
        message="article successfully deleted",
    )


@pytest.fixture
def rejected_response() -> TactillResponse:
    return TactillResponse(
        statusCode=httpx2.codes.BAD_REQUEST,
        error="Bad Request",
        message='child "name" fails because ["name" is not allowed to be empty]',
    )


@pytest.fixture
def server(account: JsonValue) -> FakeTactill:
    return FakeTactill(account=account)


@pytest.fixture
def client(server: FakeTactill) -> Iterator[TactillClient]:
    transport = httpx2.MockTransport(server.handle)
    with httpx2.Client(transport=transport) as http_client:
        yield TactillClient.create(api_key=API_KEY, http_client=http_client)


@pytest.fixture
async def aclient(server: FakeTactill) -> AsyncIterator[AsyncTactillClient]:
    transport = httpx2.MockTransport(server.handle)
    async with httpx2.AsyncClient(transport=transport) as http_client:
        yield await AsyncTactillClient.create(
            api_key=API_KEY,
            http_client=http_client,
        )
