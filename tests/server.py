import httpx2
from pydantic import BaseModel
from pydantic_core import to_jsonable_python

from tactill.types import JsonValue


class FakeTactill:
    def __init__(self, account: JsonValue) -> None:
        self.account = account
        self.content: JsonValue = {}
        self.status_code = httpx2.codes.OK
        self.connected = True

    def respond(
        self,
        content: BaseModel | list[BaseModel] | JsonValue,
        status_code: int = httpx2.codes.OK,
    ) -> None:
        self.content = to_jsonable_python(content, by_alias=True)
        self.status_code = status_code

    def disconnect(self) -> None:
        self.connected = False

    def handle(self, request: httpx2.Request) -> httpx2.Response:
        if not self.connected:
            raise httpx2.ConnectError("Connection refused", request=request)

        if request.url.path == "/v1/account/account":
            return httpx2.Response(status_code=httpx2.codes.OK, json=self.account)

        return httpx2.Response(status_code=self.status_code, json=self.content)
