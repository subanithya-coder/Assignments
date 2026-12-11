
from datetime import datetime
import playwright
from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    # Step 1: Launch Chromium
    browser = p.chromium.launch(headless=False)

    page = browser.new_page()

    # Step 2: Open Cricbuzz homepage
    page.goto("https://www.cricbuzz.com/",wait_until="domcontentloaded",timeout=30000)
    
    #Step 3: Wait for the live scores section to be visible and look up for MATCHES heading
    page.wait_for_selector(".mx-2.wb\\:mx-0",
        state="visible",
        timeout=15000
    )

    # Step 3: Extract the inner text of the selected element
    score = page.locator(".mx-2.wb\\:mx-0").inner_text()
    print (score)

    # Step 4: Save information to TXT file
    with open(
        "cricbuzz_live_scores.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(score)

    print("Live scores extracted successfully!")
    print("Saved to cricbuzz_live_scores.txt")

    # Step 5: Take a screenshot  
    screenshot_filename = f"cricbuzz_live_scores_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    page.screenshot(path=screenshot_filename)
    
    # Step 6: Close browser
    browser.close()


