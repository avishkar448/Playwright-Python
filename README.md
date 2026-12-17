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

## 🕵️ Trace Viewer

Playwright Trace Viewer is a GUI tool for exploring the recorded traces of your tests. You can step back and forward through each action of a test and see visually what was happening during each one.

### 🎬 Recording a Trace

Record traces by running your tests with the `--tracing` flag:

```bash
pytest --tracing on
```

This records the trace and saves it as `trace.zip` in your `test-results` directory.

### ⚙️ Tracing Options

- `on`: record a trace for each test
- `off`: do not record a trace (default)
- `retain-on-failure`: record a trace for each test, but remove the traces of passing tests

```bash
pytest --tracing retain-on-failure
```

### 📂 Opening the Trace

Open the saved trace using the Playwright CLI or in your browser:

```bash
playwright show-trace trace.zip
```

Or upload the `trace.zip` file at https://trace.playwright.dev/

### ✨ Features

- **Actions**
- **Screenshots**
- **Snapshots**
- **Source**
- **Call, Log, Errors**
- **Network**

Trace Viewer lets you visually debug tests by replaying each step with DOM snapshots, network requests, console logs and action metadata. It captures screenshots, shows selectors and code locations, and helps you identify issues without rerunning tests. It supports multi-page interactions and works across browsers.

## 💬 Popup Handling (Dialogs)

JavaScript popups (`alert`, `confirm`, `prompt`, `beforeunload`) are handled with the `dialog` event. Register the handler **before** the action that opens the popup.

| Method | Purpose |
|--------|---------|
| `dialog.accept()` | Clicks **OK** / **Accept** on the popup |
| `dialog.dismiss()` | Clicks **Cancel** / **Dismiss** on the popup |
| `dialog.accept("text")` | Types text into a `prompt` popup, then accepts it |
| `dialog.message` | Gets the text shown in the popup |
| `dialog.type` | Gets the popup type (`alert`, `confirm`, `prompt`, `beforeunload`) |

### ✅ Accept a popup

```python
page.on("dialog", lambda dialog: dialog.accept())
page.get_by_role("button", name="Show Alert").click()
```

### ❌ Dismiss a popup

```python
page.on("dialog", lambda dialog: dialog.dismiss())
page.get_by_role("button", name="Show Confirm").click()
```

### 📝 Handle a prompt and read its message

```python
def handle_dialog(dialog):
    print(dialog.type)       # prompt
    print(dialog.message)    # text shown in the popup
    dialog.accept("Playwright")

page.once("dialog", handle_dialog)   # once = handle only the next popup
page.get_by_role("button", name="Show Prompt").click()
```

> **Note:** If no `dialog` listener is registered, Playwright dismisses popups automatically. If a listener is registered, it must call `accept()` or `dismiss()`, otherwise the page stays blocked.

## 🖼️ frame_locator()

`page.frame_locator()` is used to find elements inside an `<iframe>`. Elements in an iframe cannot be reached directly with `page.locator()`.

```python
page.frame_locator("#my-iframe").get_by_role("button", name="Submit").click()
```

### Ways to select the frame

```python
page.frame_locator("#frame-id")                  # by id
page.frame_locator("iframe[name='frame-name']")  # by name attribute
page.frame_locator("iframe").first               # first iframe on the page
page.frame_locator("iframe").nth(1)              # second iframe on the page
```

### Nested iframes

Chain `frame_locator()` calls from the outer frame to the inner frame:

```python
page.frame_locator("#outer").frame_locator("#inner").get_by_text("Hello").click()
```

### Store the frame in a variable

```python
frame = page.frame_locator("#my-iframe")
frame.get_by_label("Email").fill("test@example.com")
frame.get_by_role("button", name="Submit").click()
```

## 🧩 Playwright CRX

Playwright CRX is the **Chrome extension** version of Playwright. It bundles the Playwright recorder (the same one used by `playwright codegen`) into the browser, so you can record and replay scripts in your normal Chrome, Chromium or Edge without any local setup.

### ✨ What it can do

- Record actions on the tabs you attach, using the context menu or the extension button
- Generate Playwright code in your preferred language, including Python
- Play back the recorded script inside the browser
- Record assertions while recording

### ⚙️ How it works

- It uses the `chrome.debugger` API to control the browser
- It does not run Python itself. It uses an internal format to replay the recorded steps and highlight the code line being executed

### ▶️ How to use

1. Install **Playwright CRX** from the Chrome Web Store
2. Attach the tab you want to record
3. Perform your actions on the page
4. Choose **Python** as the language and copy the generated code into your project

> **Note:** Playwright CRX is meant for recording and quick experiments. For full end-to-end test suites, keep using `pytest-playwright`.

## 🎥 Screencast

`page.screencast` lets you capture a page as a **video file** or as a stream of **frames**. It can also add visual decorations such as action highlights and chapter titles, which makes recordings easy to follow. It is available from Playwright Python **v1.59** onwards.

```bash
pip install --upgrade pytest-playwright
playwright install
```

| Method | Purpose |
|--------|---------|
| `page.screencast.start(path="video.webm")` | Starts recording a video and saves it to the given path |
| `page.screencast.start(on_frame=callback)` | Calls your function for every captured frame (JPEG data) |
| `page.screencast.stop()` | Stops the screencast and saves the video if one was recording |
| `page.screencast.show_actions()` | Highlights each action (clicks, typing) in the recording |
| `page.screencast.hide_actions()` | Removes the action highlights |
| `page.screencast.show_chapter("Title")` | Shows a title overlay on the page, useful for narrating the recording |
| `page.screencast.show_overlay(html)` | Adds your own HTML overlay on top of the page |
| `page.screencast.hide_overlays()` | Hides overlays without removing them |
| `page.screencast.show_overlays()` | Shows the overlays again |

### 🎬 Record a video

```python
from playwright.sync_api import Page

def test_login_video(page: Page):
    page.screencast.start(path="videos/login.webm")
    page.screencast.show_actions()

    page.goto("https://example.com/login")
    page.screencast.show_chapter("Login")
    page.get_by_label("Email").fill("test@example.com")
    page.get_by_role("button", name="Sign in").click()

    page.screencast.stop()
```

### 🖼️ Capture frames

```python
def handle_frame(frame):
    jpeg_bytes = frame["data"]    # JPEG-encoded image of the page
    print(len(jpeg_bytes))

page.screencast.start(on_frame=handle_frame)
page.goto("https://example.com")
page.screencast.stop()
```

> **Tip:** `--video on` records one video per test through pytest. Use `page.screencast` when you want to control exactly when recording starts and stops, or add chapters and action highlights.