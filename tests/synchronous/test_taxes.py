from tactill import TactillClient, Tax
from tests.server import FakeTactill


def test_get_all(
    server: FakeTactill,
    client: TactillClient,
    tax: Tax,
) -> None:
    server.respond([tax])

    results = client.taxes.get_all()

    assert results == [tax]


def test_get(
    server: FakeTactill,
    client: TactillClient,
    tax: Tax,
) -> None:
    server.respond(tax)

    result = client.taxes.get(tax_id=tax.id)

    assert result == tax
