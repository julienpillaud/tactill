from tactill import Category, CategoryCreate, CategoryUpdate, TactillClient
from tactill.entities.response import TactillResponse
from tests.server import FakeTactill


def test_get_all(
    server: FakeTactill,
    client: TactillClient,
    category: Category,
) -> None:
    server.respond([category])

    results = client.categories.get_all()

    assert results == [category]


def test_get(
    server: FakeTactill,
    client: TactillClient,
    category: Category,
) -> None:
    server.respond(category)

    result = client.categories.get(category_id=category.id)

    assert result == category


def test_create(
    server: FakeTactill,
    client: TactillClient,
    category: Category,
) -> None:
    server.respond(category)
    data = CategoryCreate(
        name=category.name,
        icon_text=category.icon_text,
        color=category.color,
    )

    result = client.categories.create(data=data)

    assert result == category


def test_update(
    server: FakeTactill,
    client: TactillClient,
    category: Category,
    update_response: TactillResponse,
) -> None:
    server.respond(update_response)
    data = CategoryUpdate(name="RHUM BLANC", color=category.color)

    result = client.categories.update(category_id=category.id, data=data)

    assert result == update_response
