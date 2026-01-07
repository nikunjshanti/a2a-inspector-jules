from playwright.sync_api import Page, expect, sync_playwright

def verify_a2a_inspector_sidebar(page: Page):
    """
    This test verifies the new sidebar functionality for the A2A Inspector.
    It checks if an agent can be added, saved, and connected to.
    """
    # 1. Arrange: Go to the application homepage.
    page.goto("http://localhost:8000")

    # 2. Act: Add a new remote agent.
    # Wait for the main content to be visible to ensure the page is loaded
    expect(page.locator(".main-content")).to_be_visible()

    # Get the input fields and the save button
    alias_input = page.locator("#new-agent-alias")
    url_input = page.locator("#new-agent-url")
    add_button = page.locator("#add-agent-btn")

    # Fill in the details for the remote agent
    agent_url = "https://a2a-id90-agent-starter-toolbox-ge-644268421851.us-central1.run.app/a2a/id90bq/.well-known/agent-card.json"
    agent_alias = "Test Agent"

    # Input the URL and alias
    alias_input.fill(agent_alias)
    url_input.fill(agent_url)

    # Click the save button
    add_button.click()

    # 3. Assert: Check that the agent was added to the sidebar.
    saved_agent_entry = page.locator(f".saved-agent-item:has-text('{agent_alias}')")
    expect(saved_agent_entry).to_be_visible()

    # 4. Act: Connect to the newly added agent.
    saved_agent_entry.click()

    # 5. Assert: Verify the agent card URL is in the input.
    agent_card_url_input = page.locator("#agent-card-url")
    expect(agent_card_url_input).to_have_value(agent_url)

    # 6. Screenshot: Capture the final result for visual verification.
    page.screenshot(path="/home/jules/verification/verification.png")

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        try:
            verify_a2a_inspector_sidebar(page)
        finally:
            browser.close()
