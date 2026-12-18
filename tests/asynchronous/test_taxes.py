import pytest

from tactill import AsyncTactillClient, Tax
from tests.server import FakeTactill


@pytest.mark.anyio
async def test_get_all(
    server: FakeTactill,
    aclient: AsyncTactillClient,
    tax: Tax,
) -> None:
    server.respond([tax])

    results = await aclient.taxes.get_all()

    assert results == [tax]


@pytest.mark.anyio
async def test_get(
    server: FakeTactill,
    aclient: AsyncTactillClient,
    tax: Tax,
) -> None:
    server.respond(tax)

    result = await aclient.taxes.get(tax_id=tax.id)

    assert result == tax
