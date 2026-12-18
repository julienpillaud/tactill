import pytest

from tactill import AsyncTactillClient
from tactill.entities.movement import Movement, MovementCreate, MovementMotive
from tests.server import FakeTactill


@pytest.mark.anyio
async def test_get_all(
    server: FakeTactill,
    aclient: AsyncTactillClient,
    movement: Movement,
) -> None:
    server.respond([movement])

    results = await aclient.movements.get_all()

    assert results == [movement]


@pytest.mark.anyio
async def test_create(
    server: FakeTactill,
    aclient: AsyncTactillClient,
    movement: Movement,
) -> None:
    server.respond(movement)
    data = MovementCreate(
        type=movement.type,
        state=movement.state,
        motive=MovementMotive.UNDEFINED,
        movements=movement.movements,
    )

    result = await aclient.movements.create(data=data)

    assert result == movement
