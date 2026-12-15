# 🎭 Playwright-Python

Playwright automation tests written in Python using pytest.

## 🛠️ Setup

```bash
pip install pytest-playwright
playwright install
```

## 🚀 Run with pytest (recommended for test suites)

```bash
pytest                                   # headless by default
pytest --headed                          # show the browser
pytest --browser firefox --browser webkit
pytest --browser-channel chrome          # use installed Chrome
pytest -n 4                              # parallel (needs pytest-xdist)
pytest -k "login"                        # filter by name
pytest --slowmo 500                      # slow down actions (ms)
pytest --tracing on --video on --screenshot on
pytest --base-url http://localhost:3000
```

## 🔍 Locators

| Locator | Purpose |
|---------|---------|
| `page.get_by_role()` | Finds elements by their ARIA role and accessibility attributes |
| `page.get_by_text()` | Finds elements by their visible text |
| `page.get_by_label()` | Finds a form control by the text of its associated label |
| `page.get_by_placeholder()` | Finds an input field by its placeholder text |
| `page.get_by_alt_text()` | Finds an element, usually an image, by its alternative text |
| `page.get_by_title()` | Finds an element by its `title` attribute |
| `page.get_by_test_id()` | Finds an element by its `data-testid` attribute (a different attribute can be configured) |