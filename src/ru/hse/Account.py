import secrets
from typing import Optional

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.OperationResponse import OperationResponse


class Account:
    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key: list[str] = []
        self.active_session = None

        for _ in range(256):
            self._private_key.append(secrets.token_hex(16))

    def get_login(self) -> str:
        return self.login

    def get_active_session(self):
        return self.active_session

    def _checked_response(self, response, allowed_codes, balance_codes):
        if response.code in allowed_codes:
            if response.code == OperationResponse.UNDEFINED_ERROR:
                return response
            return OperationResponse(response.code)
        if response.code in balance_codes and isinstance(response.body, float):
            return OperationResponse(response.code, response.body)
        return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)

    def withdraw(self, amount):
        if self.storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE
        response = self.storage.withdraw(self.login, self.active_session, amount)
        return self._checked_response(
            response,
            {
                OperationResponse.CONNECTION_ERROR,
                OperationResponse.INCORRECT_SESSION,
                OperationResponse.NOT_LOGGED,
                OperationResponse.UNDEFINED_ERROR,
            },
            {OperationResponse.NO_MONEY, OperationResponse.SUCCEED},
        )

    def deposit(self, amount):
        if self.storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE
        response = self.storage.deposit(self.login, self.active_session, amount)
        return self._checked_response(
            response,
            {
                OperationResponse.CONNECTION_ERROR,
                OperationResponse.NOT_LOGGED,
                OperationResponse.UNDEFINED_ERROR,
            },
            {OperationResponse.SUCCEED},
        )

    def get_balance(self):
        if self.storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE
        response = self.storage.get_balance(self.login, self.active_session)
        return self._checked_response(
            response,
            {
                OperationResponse.CONNECTION_ERROR,
                OperationResponse.NOT_LOGGED,
                OperationResponse.INCORRECT_SESSION,
                OperationResponse.UNDEFINED_ERROR,
            },
            {OperationResponse.SUCCEED},
        )

    def init_data_storage(self, accounts_data):
        self.storage = accounts_data
