# Agrichain QA: Selenium + Behave

UI automation for a website (https://agrichain.com/qa) that takes a string on the home page and, after clicking Submit, shows the length of the longest substring without repeating characters on a result page.

The site is hypothetical, so the locators are assumed from the screenshots.

## Structure
```
config/      config.ini (URL, browser, waits) and a small reader
features/    longest_substring.feature, environment.py (hooks), steps/
locators/    web elements for each page
pages/       page objects (BasePage, InputPage, ResultPage)
utils/       driver_factory.py (browser setup), longest_substring.py
problem1/    standalone Problem 1 answer and its tests
reports/     JUnit output
screenshots/ screenshots taken on failure
```

## Run
```bash
pip install -r requirements.txt
behave --tags=@smoke        # one quick test
behave --tags=@regression   # everything else
```
Optional: `BROWSER=firefox`, `HEADLESS=false`, `BASE_URL=<host>` to override `config.ini`.

Since the real site doesn't exist, point `BASE_URL` at a mock to run it.

## Problem 1
`problem1/solution.py` uses a sliding window with a dict of last-seen positions. O(n) time.

When a character repeats inside the current window, the window start moves just past its earlier position. Checked against brute force with `python3 problem1/test_solution.py`.

## Test cases
See [TEST_CASES.md](TEST_CASES.md) for the manual and automated lists.
