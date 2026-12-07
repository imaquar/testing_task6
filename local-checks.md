# Static analysis and test results


Overall: FAIL

## 1. Black: PASS

Command: `/Users/im.aquar/Library/Mobile Documents/com~apple~CloudDocs/HSE/testing hw6/.venv/bin/black --check --diff src`  
Exit code: `0`

```text
All done! ✨ 🍰 ✨
12 files would be left unchanged.
```

## 2. Flake8: PASS

Command: `/Users/im.aquar/Library/Mobile Documents/com~apple~CloudDocs/HSE/testing hw6/.venv/bin/flake8 src --extend-ignore=CCR001`  
Exit code: `0`

```text
(no output)
```

## 3. Cognitive complexity: PASS

Command: `/Users/im.aquar/Library/Mobile Documents/com~apple~CloudDocs/HSE/testing hw6/.venv/bin/flake8 src --max-cognitive-complexity=7 --select=CCR001`  
Exit code: `0`

```text
(no output)
```

## 4. Pyrefly: PASS

Command: `/Users/im.aquar/Library/Mobile Documents/com~apple~CloudDocs/HSE/testing hw6/.venv/bin/pyrefly check`  
Exit code: `0`

```text
 INFO Checking project configured at `/Users/im.aquar/Library/Mobile Documents/com~apple~CloudDocs/HSE/testing hw6/Task 6/pyrefly.toml`
 INFO 0 errors
```

## 5. Vulture: PASS

Command: `/Users/im.aquar/Library/Mobile Documents/com~apple~CloudDocs/HSE/testing hw6/.venv/bin/vulture src vulture_whitelist.py`  
Exit code: `0`

```text
(no output)
```

## 6. Bandit: PASS

Command: `/Users/im.aquar/Library/Mobile Documents/com~apple~CloudDocs/HSE/testing hw6/.venv/bin/bandit -r src -q`  
Exit code: `0`

```text
(no output)
```

## 7. Pytest: FAIL

Command: `/Users/im.aquar/Library/Mobile Documents/com~apple~CloudDocs/HSE/testing hw6/.venv/bin/python -m pytest -q`  
Exit code: `1`

```text
FF.....................................................................  [100%]
=================================== FAILURES ===================================
_____________ TestServerClientSystem.test_client_register_success ______________

self = <TestServerClientSystem.TestServerClientSystem object at 0x106d17ed0>

    def test_client_register_success(self):
        #arrange
        rand_value = randint(0, 2000)
        login = f"loginRegisterCorrect_{rand_value}"
    
        #act
>       account = self.client.register(login, "somePassword")

tests/ru/hse/client/TestServerClientSystem.py:77: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.client.Client.Client object at 0x1077e4830>
login = 'loginRegisterCorrect_900', password = 'somePassword'

    def register(self, login, password):
        size = len(self.account_manager.get_exceptions())
        account = self.account_manager.register(login, password)
        if account is None:
            exs = self.account_manager.get_exceptions()[size:]
            for oe in exs:
                if oe.response.code in [
                    OperationResponse.NULL_ARGUMENT,
                    OperationResponse.ALREADY_INITIATED,
                    OperationResponse.UNDEFINED_ERROR,
                    OperationResponse.CONNECTION_ERROR,
                ]:
>                   raise oe
E                   ru.hse.OperationException.OperationException: UNDEFINED ERROR[403 Client Error: Forbidden for url: http://localhost:7000/register]

src/ru/hse/client/Client.py:30: OperationException
_______________ TestServerClientSystem.test_client_login_success _______________

self = <TestServerClientSystem.TestServerClientSystem object at 0x1076442d0>

    def test_client_login_success(self):
        #arrange
        rand_value = randint(0, 2000)
        login = f"loginCorrectForRelogin_{rand_value}"
>       account = self.client.register(login, "somePassword")

tests/ru/hse/client/TestServerClientSystem.py:89: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.client.Client.Client object at 0x1077d0e10>
login = 'loginCorrectForRelogin_1122', password = 'somePassword'

    def register(self, login, password):
        size = len(self.account_manager.get_exceptions())
        account = self.account_manager.register(login, password)
        if account is None:
            exs = self.account_manager.get_exceptions()[size:]
            for oe in exs:
                if oe.response.code in [
                    OperationResponse.NULL_ARGUMENT,
                    OperationResponse.ALREADY_INITIATED,
                    OperationResponse.UNDEFINED_ERROR,
                    OperationResponse.CONNECTION_ERROR,
                ]:
>                   raise oe
E                   ru.hse.OperationException.OperationException: UNDEFINED ERROR[403 Client Error: Forbidden for url: http://localhost:7000/register]

src/ru/hse/client/Client.py:30: OperationException
=========================== short test summary info ============================
FAILED tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_register_success
FAILED tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_login_success
2 failed, 69 passed in 5.45s
```
