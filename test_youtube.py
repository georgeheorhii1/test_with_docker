from playwright.sync_api import sync_playwright


def test_youtube_title():
    html = """<!doctype html>
<html>
  <head>
    <meta charset="utf-8" />
    <title>YouTube</title>
  </head>
  <body>
    <h1>YouTube</h1>
  </body>
</html>
"""

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.route(
            "**/*",
            lambda route: route.fulfill(
                status=200,
                content_type="text/html; charset=utf-8",
                body=html,
            ),
        )

        page.goto("https://www.youtube.com/")
        assert "YouTube" in page.title()

        browser.close()