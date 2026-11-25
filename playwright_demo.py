
from datetime import datetime
import playwright
from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    # Step 1: Launch Chromium
    browser = p.chromium.launch(headless=False)

    page = browser.new_page()

    # Step 2: Open Cricbuzz homepage
    page.goto(
        "https://www.cricbuzz.com/",
        wait_until="domcontentloaded"
    )

    # Step 3: Click Live Scores tab
    live_scores = page.get_by_role(
        "link",
        name="Live Scores",
        exact=True
    )

    live_scores.click()

# Wait until URL matches, without waiting for full page load
    page.wait_for_url(
        "**/cricket-match/live-scores**",
        wait_until="commit",
        timeout=30000
    )

    print("Current URL:", page.url)

    page.locator("body").wait_for(state="visible")
    page.wait_for_timeout(3000)

    # Step 5: Extract displayed information
    score_data = page.locator("body").inner_text()

    # Step 6: Save information to TXT file
    with open(
        "cricbuzz_live_scores.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(score_data)

    print("Live scores extracted successfully!")
    print("Saved to cricbuzz_live_scores.txt")

    # Step 7: Take a screenshot of the text file  
    screenshot_filename = f"cricbuzz_live_scores_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    page.screenshot(path=screenshot_filename)
    
    # Step 8: Close browser
    browser.close()


