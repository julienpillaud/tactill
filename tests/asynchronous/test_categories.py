import pytest

from tactill import AsyncTactillClient, Category, CategoryCreate, CategoryUpdate
from tactill.entities.response import TactillResponse
from tests.server import FakeTactill


@pytest.mark.anyio
async def test_get_all(
    server: FakeTactill,
    aclient: AsyncTactillClient,
    category: Category,
) -> None:
    server.respond([category])

    results = await aclient.categories.get_all()

    assert results == [category]


@pytest.mark.anyio
async def test_get(
    server: FakeTactill,
    aclient: AsyncTactillClient,
    category: Category,
) -> None:
    server.respond(category)

    result = await aclient.categories.get(category_id=category.id)

    assert result == category


@pytest.mark.anyio
async def test_create(
    server: FakeTactill,
    aclient: AsyncTactillClient,
    category: Category,
) -> None:
    server.respond(category)
    data = CategoryCreate(
        name=category.name,
        icon_text=category.icon_text,
        color=category.color,
    )

    result = await aclient.categories.create(data=data)

    assert result == category


@pytest.mark.anyio
async def test_update(
    server: FakeTactill,
    aclient: AsyncTactillClient,
    category: Category,
    update_response: TactillResponse,
) -> None:
    server.respond(update_response)
    data = CategoryUpdate(name="RHUM BLANC", color=category.color)

    result = await aclient.categories.update(category_id=category.id, data=data)

    assert result == update_response
