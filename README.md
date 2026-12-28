# 🎭 Playwright-Python

Playwright automation tests written in Python using pytest.

## 🛠️ Setup

```bash
pip install pytest-playwright
playwright install
```

`pytest-playwright` installs Playwright and the pytest plugin. `playwright install` downloads the browsers (Chromium, Firefox and WebKit) that the tests run on.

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

A locator tells Playwright how to find an element on the page. These are the built-in ones, and Playwright recommends them first because they are easy to read and do not break easily.

| Locator | What it does |
|---------|--------------|
| `page.get_by_role()` | Finds an element by its role, such as button, link or checkbox |
| `page.get_by_text()` | Finds an element by the text shown on the page |
| `page.get_by_label()` | Finds a form field by the text of its label |
| `page.get_by_placeholder()` | Finds an input box by its placeholder text |
| `page.get_by_alt_text()` | Finds an element, usually an image, by its alternative text |
| `page.get_by_title()` | Finds an element by its `title` attribute |
| `page.get_by_test_id()` | Finds an element by its `data-testid` attribute (another attribute can be configured) |

## 🕵️ Trace Viewer

Trace Viewer is a tool with a screen where you can replay a test. You can go back and forward through each step and see what the page looked like at that moment, so finding why a test failed becomes much easier.

### 🎬 Recording a trace

```bash
pytest --tracing on
```

The trace is saved as `trace.zip` in the `test-results` folder.

### ⚙️ Tracing options

- `on`: record a trace for every test
- `off`: do not record any trace (default)
- `retain-on-failure`: record every test, but keep the trace only for the tests that fail

```bash
pytest --tracing retain-on-failure
```

### 📂 Opening the trace

```bash
playwright show-trace trace.zip
```

You can also upload the `trace.zip` file at https://trace.playwright.dev/ and view it in the browser.

### ✨ What you can see

- **Actions:** the list of steps the test performed
- **Screenshots:** how the page looked at each step
- **Snapshots:** the page structure (DOM) at each step
- **Source:** the line of test code that ran
- **Call, Log, Errors:** details of each call, the logs and any errors
- **Network:** all requests and responses

## 💬 Popup Handling (Dialogs)

Popups such as `alert`, `confirm` and `prompt` are browser dialogs that block the page until someone answers them. Playwright handles them with the `dialog` event.

| Method | What it does |
|--------|--------------|
| `dialog.accept()` | Clicks **OK** on the popup |
| `dialog.dismiss()` | Clicks **Cancel** on the popup |
| `dialog.accept("text")` | Types the text into a `prompt` popup and clicks OK |
| `dialog.message` | Gives the text shown in the popup |
| `dialog.type` | Gives the kind of popup (`alert`, `confirm`, `prompt` or `beforeunload`) |

**Things to remember**

- Set up the dialog handler **before** the click that opens the popup, otherwise the popup is missed.
- `page.on("dialog", ...)` handles every popup, and `page.once("dialog", ...)` handles only the next one.
- If you do not set up any handler, Playwright dismisses popups automatically.
- If you set up a handler, it must call `accept()` or `dismiss()`, otherwise the page stays stuck.

## 🖼️ frame_locator()

An iframe is a web page placed inside another web page. Elements inside an iframe cannot be found with the normal `page.locator()`. Use `page.frame_locator()` to go inside the iframe first, then find the element as usual.

- **Choose the frame** by id or name with a selector such as `#frame-id` or `iframe[name='frame-name']`, or by position with `.first` or `.nth(1)`.
- **Nested iframes:** call `frame_locator()` again on the result to go into the inner frame.
- **Save the frame:** store the result in a variable and reuse it for every element in that iframe.

## 🧩 Playwright CRX

Playwright CRX is Playwright as a **Chrome extension**. It brings the Playwright recorder (the same one used by `playwright codegen`) into your normal browser, so you can record and replay steps without any local setup.

**What it can do**

- Record your actions on the tab you attach
- Generate Playwright code in your preferred language, including Python
- Play back the recorded steps inside the browser

**How to use**

1. Install **Playwright CRX** from the Chrome Web Store
2. Attach the tab you want to record
3. Perform your actions on the page
4. Choose **Python** as the language and copy the generated code into your project

> **Note:** CRX is best for recording and quick experiments. For full test suites, keep using `pytest-playwright`.

## 🎥 Screencast

`page.screencast` records a page as a **video** or captures it as a stream of **frames** (images). It can also show the actions being performed and add chapter titles, which makes recordings easy to follow. It needs Playwright Python **v1.59** or newer:

```bash
pip install --upgrade pytest-playwright
```

| Method | What it does |
|--------|--------------|
| `page.screencast.start(path="video.webm")` | Starts recording a video and saves it to the given file |
| `page.screencast.start(on_frame=callback)` | Calls your function for every captured frame (JPEG image) |
| `page.screencast.stop()` | Stops recording and saves the video |
| `page.screencast.show_actions()` | Highlights each action, such as clicks and typing |
| `page.screencast.show_chapter("Title")` | Shows a title on the page for a short time (2 seconds by default) |

> **Note:** `--video on` records one video per test automatically. Use `page.screencast` when you want to choose exactly when recording starts and stops.

## ⏱️ Timeouts

Playwright waits automatically for elements and pages. If the wait runs out, the test fails with a `TimeoutError`. Each kind of wait has its own timeout.

| Timeout | Default | What it covers |
|---------|---------|----------------|
| 🧪 Test timeout | No limit in pytest (add `pytest-timeout`) | The whole test from start to end |
| ⚡ Action timeout | `30s` | Actions such as `click`, `fill` and `check` |
| 🌐 Navigation timeout | `30s` | Page loads such as `goto`, `reload`, `go_back` and `go_forward` |
| 🔎 Expect timeout | `5s` | Assertions such as `to_be_visible()` |
| 📄 Page timeout | Uses the defaults above | Timeouts set for one page with `page.set_default_timeout()` and `page.set_default_navigation_timeout()` |
| 🛑 Explicit wait | None | `page.wait_for_timeout()`, a fixed pause (avoid) |

**Priority (highest first):** timeout given in the call, then the page default, then the context default.

### ⚡ Action timeout

Wait at most 3 seconds for this one click (the default is 30 seconds):

```python
def test_action_timeout(page):
    page.goto("https://example.com")
    page.get_by_role("button", name="Save").click(timeout=3000)
```

### 🌐 Navigation timeout

Wait at most 60 seconds for this page to load:

```python
def test_navigation_timeout(page):
    page.goto("https://example.com", timeout=60000)
```

### 🔎 Expect timeout

Wait at most 10 seconds for the text to appear (the default is 5 seconds):

```python
from playwright.sync_api import expect

def test_expect_timeout(page):
    page.goto("https://example.com")
    expect(page.get_by_text("Welcome")).to_be_visible(timeout=10000)
```

Change it for every assertion:

```python
expect.set_options(timeout=10000)
```

### 📄 Page timeout

Change the default for every action and every page load on this page:

```python
def test_page_timeout(page):
    page.set_default_timeout(10000)               # actions: click, fill, check...
    page.set_default_navigation_timeout(30000)    # page loads: goto, reload...
    page.goto("https://example.com")
    page.get_by_role("link", name="More").click()
```

The same two methods exist on `context` and apply to every page in it.

### 🧪 Test timeout

`pytest-playwright` does not stop a test that runs too long. To add a limit, install the plugin:

```bash
pip install pytest-timeout
pytest --timeout=60
```

### 🛑 Explicit wait (avoid)

`wait_for_timeout()` always waits the full time, even if the page is ready, so tests become slow and unreliable:

```python
page.wait_for_timeout(3000)    # always waits 3 seconds
```

Wait for a condition instead. It continues as soon as the page is ready:

```python
expect(page.get_by_text("Done")).to_be_visible()    # wait until the text shows
page.wait_for_url("**/success")                     # wait until the URL changes
```

## 🔌 API Testing

Playwright can test a backend API directly, without opening a browser page. It sends HTTP requests (GET, POST, PUT and so on) from Python and lets you check the response. No extra installation is needed, because it comes with `pytest-playwright`.

### 🎯 Where it is useful

- **Test the API itself:** send requests to the server and check the status and data that come back.
- **Prepare data before a browser test:** for example, create a user through the API and then log in through the page.
- **Check the result after a browser test:** after clicking Save on the page, call the API to confirm the data was really stored.

### 🧰 Ways to get a request object

| Option | What it does |
|--------|--------------|
| `playwright.request.new_context()` | Creates a separate API client that does not use a browser. You can set a `base_url` and common headers once |
| `page.request` | Sends requests using the same cookies and login as the browser page |
| `context.request` | Same as above, but for a whole browser context |

Call `dispose()` on a client you created with `new_context()` when you are finished with it.

### 📨 Request methods

| Method | What it does |
|--------|--------------|
| `request.get()` | Reads data |
| `request.post()` | Creates new data |
| `request.put()` | Replaces existing data |
| `request.patch()` | Updates part of existing data |
| `request.delete()` | Deletes data |

### ⚙️ Request options

| Option | What it does |
|--------|--------------|
| `params` | Adds query parameters to the URL |
| `data` | Sends a JSON body (a dictionary becomes JSON) |
| `form` | Sends form data |
| `multipart` | Sends form data with files |
| `headers` | Adds request headers, such as an authorization token |
| `timeout` | Maximum wait time in milliseconds |
| `fail_on_status_code` | When `True`, raises an error for any status code that is not 2xx or 3xx |

### 📩 Reading the response

| Property or method | What it gives |
|--------------------|---------------|
| `response.status` | The status code, such as 200 or 404 |
| `response.ok` | `True` when the status is 200 to 299 |
| `response.json()` | The body converted to a Python dictionary or list |
| `response.text()` | The body as plain text |
| `response.headers` | The response headers |
| `expect(response).to_be_ok()` | An assertion that passes only when the status is 200 to 299 |

> **Note:** API testing sends real requests to the real server. To fake a response inside a browser test instead, use `page.route()`, which is covered in the next section.

## 🎭 Mock API (route)

Mocking means answering a request with fake data instead of calling the real server. With `page.route()`, Playwright catches the requests that the browser page sends, and your test decides what happens to each one. The page behaves as if the server really answered, so you can test the page alone, without needing a working backend.

### 🎯 Where it is useful

- **Fake data:** show the page with data you control, such as an empty list or a very long list.
- **Test errors:** return a 404 or 500 error to check that the page shows a proper error message.
- **Block unwanted requests:** stop images, ads or analytics from loading to make tests faster.
- **Change a real response:** let the request go to the server, then edit the answer before the page receives it.
- **Work without the backend:** run UI tests when the API is down or not ready yet.

### 🧰 Where to set up a route

| Option | What it does |
|--------|--------------|
| `page.route(url, handler)` | Applies to one page only |
| `context.route(url, handler)` | Applies to every page in the browser context |
| `page.unroute(url)` | Removes a route for that URL |

The first value is the **URL pattern** to catch, and the second is the **handler**, a function that receives the `route` object.

### 🔗 URL patterns

| Pattern | What it matches |
|---------|-----------------|
| `"**/api/users"` | Any URL that ends with `/api/users` (glob pattern, `**` means any text) |
| `"**/*.{png,jpg}"` | All PNG and JPG images |
| A regular expression | URLs that match the expression |

### 🛠️ What the handler can do with a route

| Method | What it does |
|--------|--------------|
| `route.fulfill()` | Answers the request with your own response. You can set `status`, `headers`, `body`, `json` or a `path` to a file |
| `route.continue_()` | Sends the request to the server, optionally changing the URL, method, headers or body first |
| `route.abort()` | Cancels the request, as if the network failed |
| `route.fetch()` | Sends the request to the server and gives you the real response, so you can edit it and then pass it to `fulfill()` |
| `route.request` | The request being handled, with its URL, method, headers and body |

Note the underscore in `continue_()`, because `continue` is a reserved word in Python.

### ⚠️ Things to remember

- **Set the route before the action** that sends the request, for example before `page.goto()`, otherwise the request is missed.
- **Every caught request must be answered.** The handler must call `fulfill()`, `continue_()` or `abort()`, otherwise the request hangs.
- **Only browser requests are caught.** Requests sent with `page.request` or an API client are not affected by `page.route()`.

## 🔐 Storage State

Storage state is a saved copy of a logged-in browser session. Playwright writes it to a JSON file, and any later test can load that file to start already logged in. This way you log in **once** and skip the login steps in every other test, which makes the suite faster and more stable.

### 📦 What is saved

| Item | Saved in the file? |
|------|--------------------|
| Cookies | Yes |
| Local storage | Yes |
| Session storage | No |

### 🔄 How it works

1. **Log in once:** run the login steps in a test or a setup step.
2. **Save the state:** write the session to a file such as `auth.json`.
3. **Reuse it:** create the browser context with that file, and the page opens already logged in.

Every test still gets its own fresh browser context, so tests stay separate from each other. They just start with the saved login.

### 🧰 Methods and options

| Method or option | What it does |
|------------------|--------------|
| `context.storage_state(path="auth.json")` | Saves the cookies and local storage of the context to a file |
| `browser.new_context(storage_state="auth.json")` | Creates a context that starts with the saved session |
| `browser_context_args` fixture | In `pytest-playwright`, override this fixture and add `storage_state` so every test starts with the saved session |

### ⌨️ Commands

Log in by hand in the browser that opens, then close it, and the session is saved to `auth.json`:

```bash
playwright codegen --save-storage=auth.json https://example.com
```

Open a page that starts with the saved session:

```bash
playwright codegen --load-storage=auth.json https://example.com
```

### ⚠️ Things to remember

- **Do not push it to GitHub.** The file contains real login cookies and tokens. Add `auth.json` to `.gitignore`.
- **Save after the login is finished.** Wait until the logged-in page is visible before saving.
- **Sessions expire.** If tests suddenly show the login page again, create the file again.
- **One file per user.** If tests need different roles, such as admin and normal user, save one file for each.

## 🧪 Fixture

A fixture is a small piece of setup code that pytest prepares **before** a test and cleans up **after** it. A test asks for a fixture by writing its name as a parameter, and pytest hands over the ready object. This keeps setup (open a browser, log in, create data) out of the tests, so tests stay short and the same setup is never copied again and again.

### 🧰 Built-in fixtures from pytest-playwright

| Fixture | What it gives | Scope |
|---------|---------------|-------|
| `page` | A fresh browser tab, new for every test | function |
| `context` | A fresh browser context (like a new browser profile), new for every test | function |
| `new_context` | A function that creates extra contexts, for tests that need two users at the same time | function |
| `browser` | The browser that is launched once and shared by all tests | session |
| `playwright` | The main Playwright object, used for API clients and device settings | session |
| `base_url` | The value passed with `--base-url` | session |
| `browser_type_launch_args` | Settings used to start the browser, such as `headless` or `slow_mo`. Override it to change them | session |
| `browser_context_args` | Settings used to create each context, such as `viewport`, `locale` or `storage_state`. Override it to change them | session |

### 📏 Scope: how long a fixture lives

| Scope | The fixture is created | Typical use |
|-------|------------------------|-------------|
| `function` | Once for every test (default) | A fresh `page` for each test |
| `class` | Once for every test class | Shared setup inside a class |
| `module` | Once for every test file | Data used by all tests in a file |
| `session` | Once for the whole test run | Browser launch, login that is shared by all tests |

A bigger scope is faster because the setup runs only once, but tests share the same object, so they can affect each other.

### 🧱 Parts of a fixture

| Part | What it does |
|------|--------------|
| `@pytest.fixture` | Marks a function as a fixture |
| `scope="..."` | Chooses how long the fixture lives (default is `function`) |
| `yield` | Gives the object to the test. The code **before** `yield` is setup, and the code **after** it is cleanup that runs even if the test fails |
| `autouse=True` | Runs the fixture for every test automatically, without asking for it |
| `params=[...]` | Runs the test once for each value, for example once per user role |
| `conftest.py` | A special file where fixtures are kept so every test file in that folder can use them without importing |

### 🛠️ Common uses in Playwright

- **Login once and reuse it:** a session fixture logs in and saves the storage state, and every test starts logged in.
- **Set timeouts for every test:** an `autouse` fixture sets the page defaults before each test.
- **Change browser settings:** override `browser_context_args` for the screen size, language or time zone, and `browser_type_launch_args` for slow motion or Chrome flags.
- **Create and delete test data:** setup before `yield` creates the data, and cleanup after `yield` removes it.
- **Page objects:** a fixture creates the page object and hands it to the test.

### ⌨️ Commands

```bash
pytest --fixtures                  # list every fixture that is available
pytest --setup-show                # show when each fixture is set up and cleaned up
```

### ⚠️ Things to remember

- **Use `yield`, not `return`,** when cleanup is needed, so the cleanup code always runs.
- **Put shared fixtures in `conftest.py`.** pytest finds the file by itself, so no import is needed.
- **A fixture can only use fixtures of the same or a bigger scope.** For example, a `session` fixture cannot use `page`, because `page` lives only for one test.
- **Do not overuse `autouse`.** It runs for every test, even when a test does not need it.

## 📊 Pytest HTML Reporting

`pytest-html` is a plugin that saves the test results into an **HTML report file** that you can open in any browser, keep, or share with your team. The report shows how many tests passed, failed or were skipped, how long each test took, and the error details for every failure.

### 📥 Installation

```bash
pip install pytest-html
```

### ▶️ Generate a report

Run one test file and create a report that is a **single file** (easy to share):

```bash
pytest test_login.py --html=report.html --self-contained-html
```

Run a test file with detailed output, save the report in a `report` folder, and add your own CSS file to change how the report looks:

```bash
pytest tests/test_login.py -v --html=report/report.html --self-contained-html --css=report/report.css
```

Open the `.html` file in a browser to see the report.

### 🧰 Options used

| Option | What it does |
|--------|--------------|
| `tests/test_login.py` | The test file to run. Leave it out to run all tests |
| `-v` | Verbose mode. Shows the name and result of every test in the terminal |
| `--html=path` | Creates the report at the given path. The folder is created if it does not exist |
| `--self-contained-html` | Puts the styles and images inside the one HTML file, so the report works when you email it or move it to another place |
| `--css=path` | Adds your own CSS file to change the colours and layout of the report |

### ⚠️ Things to remember

- **Create the CSS file first.** `--css=report/report.css` needs the file to exist.
- **Playwright files are not inside the report.** Screenshots, videos and traces are saved in the `test-results` folder.
- **Each run replaces the old report** when the path is the same.
- **Do not push reports to GitHub.** Add `report/` and `report.html` to `.gitignore`.

## 📈 Allure Reporting

Allure is a reporting tool that turns test results into a rich **web dashboard** with graphs, steps, grouped results and failure details. It works in two parts: pytest first saves the raw results into a folder, and then the Allure command line builds the dashboard from that folder.

### 📥 Installation (Windows)

**1. Install the Python plugin.** This lets pytest write the Allure results:

```bash
pip install allure-pytest
```

**2. Install Java.** The Allure command line needs Java (JDK 8 or newer). Check it with:

```bash
java -version
```

**3. Install the Allure command line.** If you have Node.js installed, run this in PowerShell:

```bash
npm install -g allure-commandline
```

Official guide: https://allurereport.org/docs/v2/install-for-nodejs/

**4. Check the installation.** Close the current PyCharm terminal, open a new one and run:

```bash
allure --version
```

If a version number is shown, the installation is successful.

### 🛠️ If `allure` is not recognised

Windows may not know where npm installs global commands. Find the folder with:

```bash
npm config get prefix
```

Add the folder shown to your Windows user `PATH`, then open a new terminal and run `allure --version` again.

### ▶️ Generate the results

Run the tests from your project root and tell pytest where to save the Allure results:

```bash
pytest tests/test_login.py -v --alluredir=allure-results
```

This creates an `allure-results` folder with raw result files. It is not the report yet.

### 🌐 Open the Allure dashboard

```bash
allure serve allure-results
```

This builds the report from the results and opens it in your browser. Stop it with `Ctrl + C` in the terminal.

### ⚠️ Things to remember

- **Allure needs both parts.** `allure-pytest` creates the results, and the Allure command line builds the report.
- **Results add up between runs.** Add `--clean-alluredir` to the pytest command (or delete the folder) to get a clean report.
- **Playwright files are not added automatically.** Screenshots, videos and traces stay in `test-results`.
- **Do not push the results to GitHub.** Add `allure-results/` to `.gitignore`.
- **Open a new terminal after installing.** An old terminal does not see the new `PATH`.

## ⚙️ pytest.ini

`pytest.ini` is the pytest configuration file. It stores your default settings so you do not have to type them in the terminal every time. After you add the options once, a short `pytest` command behaves as if you had typed the full command.

### 📍 Where to put it

Create a file named `pytest.ini` in the **root folder of your project**, next to the `tests` folder, and run pytest from there. pytest finds the file automatically.

### 📝 Example

```ini
[pytest]
addopts = --html=reports/report.html --self-contained-html
```

Now this short command creates the report every time:

```bash
pytest
```

### 🔎 What each line means

| Line | What it does |
|------|--------------|
| `[pytest]` | Starts the pytest settings section. Every setting below it belongs to pytest |
| `addopts` | Short for "add options". These options are added to every pytest command automatically |
| `--html=reports/report.html` | Creates an HTML test report at `reports/report.html` (needs `pytest-html`) |
| `--self-contained-html` | Puts the CSS and images inside the HTML file, so the report is a single file that is easy to share |

### 🧰 Other useful settings

| Setting | What it does |
|---------|--------------|
| `addopts = -v` | Always shows the detailed test names and results in the terminal |
| `addopts = --headed` | Always runs the tests with a visible browser |
| `addopts = --alluredir=allure-results` | Always saves Allure results (needs `allure-pytest`) |
| `testpaths = tests` | Tells pytest to look for tests only in the `tests` folder |
| `markers = smoke: quick checks` | Registers your own test labels, so pytest does not show warnings for them |

### ⚠️ Things to remember

- **Name and place matter.** The file must be called exactly `pytest.ini` and must be in the folder from which you run pytest.
- **The plugin must be installed.** If `pytest-html` is missing, pytest stops with an "unrecognized arguments" error.
- **Ignore it for one run** by clearing the value: `pytest -o addopts=""`
- **Keep the file in Git.** Unlike reports and results, `pytest.ini` is part of the project and should be pushed to GitHub.

## 🏷️ Markers

A marker is a label that you stick on a test using `@pytest.mark.name` above the test function. pytest and its plugins read these labels and act on them, for example to skip a test, run it only on one browser, or let you run only the tests that carry a certain label.

### 🎭 Playwright markers

| Marker | What it does |
|--------|--------------|
| `@pytest.mark.skip_browser("firefox")` | Skips the test when it runs on the named browser |
| `@pytest.mark.only_browser("chromium")` | Runs the test only on the named browser and skips it on the others |
| `@pytest.mark.browser_context_args(...)` | Changes the browser context settings for that one test only, such as `locale`, `timezone_id` or `viewport` |

Browser names are `chromium`, `firefox` and `webkit`. These markers matter when you run the same tests on several browsers:

```bash
pytest --browser chromium --browser firefox --browser webkit
```

### 🧱 Built-in pytest markers

| Marker | What it does |
|--------|--------------|
| `@pytest.mark.skip(reason="...")` | Always skips the test and shows the reason |
| `@pytest.mark.skipif(condition, reason="...")` | Skips the test only when the condition is true |
| `@pytest.mark.xfail` | Marks a test as "expected to fail", such as a known bug. It does not break the run |
| `@pytest.mark.parametrize(...)` | Runs the same test several times with different values |

### 🔖 Custom markers

You can create your own labels to group tests, such as `smoke` or `regression`. Put the label on a test with `@pytest.mark.smoke`, and register it in `pytest.ini` so pytest knows it is intentional:

```ini
[pytest]
markers =
    smoke: quick checks of the main features
    regression: full set of tests before a release
```

### ▶️ Run tests by marker

```bash
pytest -m smoke                       # run only the smoke tests
pytest -m "smoke or regression"       # run tests with either label
pytest -m "not slow"                  # run everything except slow tests
pytest --markers                      # list every available marker
```

A marker can be placed above a test function (that one test), above a test class (every test inside it), or as `pytestmark = pytest.mark.smoke` at the top of a file (every test in the file).

### ⚠️ Things to remember

- **Register custom markers.** An unregistered marker still works, but pytest shows a warning. Add `--strict-markers` in `addopts` to turn the warning into an error.
- **`-m` and `-k` are different.** `-m` selects by marker label, while `-k` selects by part of the test name.
- **Browser markers need the browser option.** `skip_browser` and `only_browser` show their effect only when tests run on more than one browser.

## 🏗️ Page Object Model (POM)

Page Object Model is a way of organising test code. Each page of the website (login page, home page, cart page and so on) gets its own **class**. The class keeps two things in one place: the **locators** of that page and the **actions** a user can do on it, such as "log in" or "add to cart". The tests then only call these actions and do not touch locators directly.

### 🤔 Why use it

| Without POM | With POM |
|-------------|----------|
| The same locator is written in many tests | Each locator is written once, in the page class |
| If the page changes, every test must be edited | If the page changes, only the page class is edited |
| Tests are long and hard to read | Tests read like simple steps, such as `login_page.login(user, password)` |

### 📁 Folder structure

```
project/
├── pages/
│   ├── __init__.py
│   ├── base_page.py        # common actions shared by all pages
│   ├── login_page.py       # locators and actions of the login page
│   └── home_page.py        # locators and actions of the home page
├── tests/
│   ├── __init__.py
│   ├── test_login.py       # tests only call page methods
│   └── test_home.py
├── conftest.py             # fixtures that create the page objects
└── pytest.ini
```

### 🧱 What goes where

| Part | What it contains |
|------|------------------|
| **Page class** (in `pages/`) | One class for each page. It receives the Playwright `page` when it is created |
| **Locators** | Defined once, usually in the class constructor (`__init__`), for example the username box, password box and login button |
| **Action methods** | One method for each thing a user does, such as `open()`, `login()` or `search()`. Each method uses the locators |
| **Base page** (optional) | A parent class with common actions that every page class inherits |
| **Test file** (in `tests/`) | Creates the page object, calls its methods and checks the result |
| **Fixture** (in `conftest.py`) | Creates the page object for the test, built from the built-in `page` fixture |

### ✅ Good practices

- **One class for each page** (or for each big part of a page, such as a menu or a table).
- **Keep locators inside the page class only.** A test file should not contain any `get_by_...` or `locator()` call.
- **Name methods after user actions,** such as `login()` or `add_to_cart()`, not after clicks such as `click_button()`.
- **Keep checks (`expect`) in the tests,** and keep the page class for finding elements and doing actions.
- **Return another page object** when an action moves to a new page. For example, `login()` can return a `HomePage` object.

### ⚠️ Things to remember

- **Playwright locators are lazy.** A locator saved in `__init__` searches the page only when you use it, so it is safe to define all locators at the start.
- **Run pytest from the project root,** so Python can find the `pages` folder when the tests import it. Add `__init__.py` files if imports do not work.