# Static analysis and test results


Overall: PASS

## 1. Black: PASS

Command: `/opt/hostedtoolcache/Python/3.13.18/x64/bin/black --check --diff src`  
Exit code: `0`

```text
All done! ✨ 🍰 ✨
11 files would be left unchanged.
```

## 2. Flake8: PASS

Command: `/opt/hostedtoolcache/Python/3.13.18/x64/bin/flake8 src --extend-ignore=CCR001`  
Exit code: `0`

```text
(no output)
```

## 3. Cognitive complexity: PASS

Command: `/opt/hostedtoolcache/Python/3.13.18/x64/bin/flake8 src --max-cognitive-complexity=7 --select=CCR001`  
Exit code: `0`

```text
(no output)
```

## 4. Pyrefly: PASS

Command: `/opt/hostedtoolcache/Python/3.13.18/x64/bin/pyrefly check`  
Exit code: `0`

```text
 INFO Checking project configured at `/home/runner/work/testing_task6/testing_task6/pyrefly.toml`
 INFO 0 errors
```

## 5. Vulture: PASS

Command: `/opt/hostedtoolcache/Python/3.13.18/x64/bin/vulture src vulture_whitelist.py`  
Exit code: `0`

```text
(no output)
```

## 6. Bandit: PASS

Command: `/opt/hostedtoolcache/Python/3.13.18/x64/bin/bandit -r src -q`  
Exit code: `0`

```text
(no output)
```

## 7. Pytest: PASS

Command: `/opt/hostedtoolcache/Python/3.13.18/x64/bin/python -m pytest -q`  
Exit code: `0`

```text
.......................................................................  [100%]
71 passed in 6.27s
```
