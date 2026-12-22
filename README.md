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

Run your tests with the `--tracing` flag:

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

Because everything is recorded, you can find the problem without running the test again. It works with multiple pages and across browsers.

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

**Ways to choose the frame**

- By id or by name, using a selector such as `#frame-id` or `iframe[name='frame-name']`
- By position, using `.first` or `.nth(1)` when the page has more than one iframe

**Other points**

- **Nested iframes:** call `frame_locator()` again on the result to go into the inner frame.
- **Save the frame:** store the result in a variable and reuse it for every element in that iframe.

## 🧩 Playwright CRX

Playwright CRX is Playwright as a **Chrome extension**. It brings the Playwright recorder (the same one used by `playwright codegen`) into your normal browser, so you can record and replay steps without any local setup.

### ✨ What it can do

- Record your actions on the tab you attach
- Generate Playwright code in your preferred language, including Python
- Play back the recorded steps inside the browser
- Record assertions while recording

### ⚙️ How it works

- It controls the browser through the `chrome.debugger` API.
- It does not run Python. It replays the steps in its own way and highlights the code line being executed.

### ▶️ How to use

1. Install **Playwright CRX** from the Chrome Web Store
2. Attach the tab you want to record
3. Perform your actions on the page
4. Choose **Python** as the language and copy the generated code into your project

> **Note:** CRX is best for recording and quick experiments. For full test suites, keep using `pytest-playwright`.

## 🎥 Screencast

`page.screencast` records a page as a **video** or captures it as a stream of **frames** (images). It can also show the actions being performed and add chapter titles, which makes recordings easy to follow. It needs Playwright Python **v1.59** or newer.

```bash
pip install --upgrade pytest-playwright
playwright install
```

| Method | What it does |
|--------|--------------|
| `page.screencast.start(path="video.webm")` | Starts recording a video and saves it to the given file |
| `page.screencast.start(on_frame=callback)` | Calls your function for every captured frame (JPEG image) |
| `page.screencast.stop()` | Stops recording and saves the video |
| `page.screencast.show_actions()` | Highlights each action, such as clicks and typing |
| `page.screencast.hide_actions()` | Removes the action highlights |
| `page.screencast.show_chapter("Title")` | Shows a title on the page for a short time (2 seconds by default) |
| `page.screencast.show_overlay(html)` | Adds your own HTML on top of the page |
| `page.screencast.hide_overlays()` | Hides the overlays without removing them |
| `page.screencast.show_overlays()` | Shows the hidden overlays again |

> **Tip:** `--video on` records one video per test automatically. Use `page.screencast` when you want to choose exactly when recording starts and stops.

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

Change it for every assertion in the test:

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

Or set a limit on one test only (in seconds):

```python
import pytest

@pytest.mark.timeout(120)
def test_slow_flow(page):
    page.goto("https://example.com")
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

> **Tip:** Increase a timeout only for the slow step, not for the whole suite. A big timeout can hide flaky tests.

## 🔌 API Testing

Playwright can test a backend API directly, without opening a browser page. It sends HTTP requests (GET, POST, PUT and so on) from Python and lets you check the response. No extra installation is needed, because it comes with `pytest-playwright`.

```bash
pytest -k "api"
```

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
| `request.head()` | Gets only the response headers |
| `request.fetch()` | Sends a request with any method you choose |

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

> **Note:** API testing sends real requests to the real server. To fake a response inside a browser test instead, use `page.route()`, which is a different feature.