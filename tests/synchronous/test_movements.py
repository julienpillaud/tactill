from tactill import TactillClient
from tactill.entities.movement import Movement, MovementCreate, MovementMotive
from tests.server import FakeTactill


def test_get_all(
    server: FakeTactill,
    client: TactillClient,
    movement: Movement,
) -> None:
    server.respond([movement])

    results = client.movements.get_all()

    assert results == [movement]


def test_create(
    server: FakeTactill,
    client: TactillClient,
    movement: Movement,
) -> None:
    server.respond(movement)
    data = MovementCreate(
        type=movement.type,
        state=movement.state,
        motive=MovementMotive.UNDEFINED,
        movements=movement.movements,
    )

    result = client.movements.create(data=data)

    assert result == movement
