# Static analysis and test results


Overall: PASS

## 1. Black: PASS

Command: `/Users/im.aquar/Library/Mobile Documents/com~apple~CloudDocs/HSE/testing hw6/.venv/bin/black --check --diff src`  
Exit code: `0`

```text
All done! ✨ 🍰 ✨
11 files would be left unchanged.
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

## 7. Pytest: PASS

Command: `/Users/im.aquar/Library/Mobile Documents/com~apple~CloudDocs/HSE/testing hw6/.venv/bin/python -m pytest -q`  
Exit code: `0`

```text
.......................................................................  [100%]
71 passed in 5.94s
```
