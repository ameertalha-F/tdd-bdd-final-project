"""
Step definitions for Product UI tests using Selenium
"""
import time
from behave import given, when, then
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.keys import Keys

BASE_URL = "http://localhost:5000"  # Update with your UI URL

def create_webdriver():
    """Create and return a WebDriver instance"""
    # Use Chrome headless for CI/CD
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(options=options)

@given('I am on the product management page')
def step_impl(context):
    """Navigate to product management page"""
    context.driver = create_webdriver()
    context.driver.get(f"{BASE_URL}/ui/products")
    # Wait for page to load
    WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )

@given('I am on the homepage')
def step_impl(context):
    """Navigate to homepage"""
    context.driver = create_webdriver()
    context.driver.get(BASE_URL)
    WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )

@when('I click on the "{button_text}" button for product "{product_name}"')
def step_impl(context, button_text, product_name):
    """Click a button for a specific product"""
    # Find the row containing the product
    rows = context.driver.find_elements(By.CSS_SELECTOR, "tbody tr")
    for row in rows:
        if product_name in row.text:
            # Find the button within this row
            buttons = row.find_elements(By.TAG_NAME, "button")
            for button in buttons:
                if button_text.lower() in button.text.lower():
                    button.click()
                    time.sleep(1)  # Wait for action to complete
                    return
    
    raise Exception(f"Product '{product_name}' or button '{button_text}' not found")

@then('I should see the product details for "{product_name}"')
def step_impl(context, product_name):
    """Verify product details are displayed"""
    # Wait for details to load
    WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "product-details"))
    )
    # Check that product name is in the details
    details = context.driver.find_element(By.CLASS_NAME, "product-details")
    assert product_name in details.text

@then('the product price should be "{price}"')
def step_impl(context, price):
    """Verify product price"""
    # Check if price appears on page
    page_text = context.driver.find_element(By.TAG_NAME, "body").text
    assert price in page_text

@then('the product category should be "{category}"')
def step_impl(context, category):
    """Verify product category"""
    page_text = context.driver.find_element(By.TAG_NAME, "body").text
    assert category in page_text

@then('the product availability should be "{availability}"')
def step_impl(context, availability):
    """Verify product availability"""
    page_text = context.driver.find_element(By.TAG_NAME, "body").text
    assert availability in page_text

@when('I click on the "Edit" button for product "{product_name}"')
def step_impl(context, product_name):
    """Click edit button for a product"""
    rows = context.driver.find_elements(By.CSS_SELECTOR, "tbody tr")
    for row in rows:
        if product_name in row.text:
            edit_button = row.find_element(By.LINK_TEXT, "Edit")
            edit_button.click()
            time.sleep(1)
            return
    
    raise Exception(f"Product '{product_name}' not found")

@when('I change the name to "{new_name}"')
def step_impl(context, new_name):
    """Change product name in edit form"""
    name_field = WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.ID, "name"))
    )
    name_field.clear()
    name_field.send_keys(new_name)

@when('I change the price to "{new_price}"')
def step_impl(context, new_price):
    """Change product price in edit form"""
    price_field = context.driver.find_element(By.ID, "price")
    price_field.clear()
    price_field.send_keys(new_price)

@when('I change the category to "{category}"')
def step_impl(context, category):
    """Change product category in edit form"""
    category_dropdown = context.driver.find_element(By.ID, "category")
    category_dropdown.send_keys(category)

@when('I click the "Update" button')
def step_impl(context):
    """Click update button"""
    update_button = context.driver.find_element(By.ID, "update-button")
    update_button.click()
    time.sleep(1)

@then('I should see "{message}"')
def step_impl(context, message):
    """Verify success message"""
    # Wait for flash message
    WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "flash-message"))
    )
    flash = context.driver.find_element(By.CLASS_NAME, "flash-message")
    assert message in flash.text

@then('the product "{product_name}" should appear in the list')
def step_impl(context, product_name):
    """Verify product appears in list"""
    page_text = context.driver.find_element(By.TAG_NAME, "body").text
    assert product_name in page_text

@when('I click on the "Delete" button for product "{product_name}"')
def step_impl(context, product_name):
    """Click delete button for a product"""
    rows = context.driver.find_elements(By.CSS_SELECTOR, "tbody tr")
    for row in rows:
        if product_name in row.text:
            delete_button = row.find_element(By.CLASS_NAME, "delete-button")
            delete_button.click()
            time.sleep(1)
            return
    
    raise Exception(f"Product '{product_name}' not found")

@when('I confirm the deletion')
def step_impl(context):
    """Confirm deletion in modal"""
    # Handle modal confirmation
    confirm_button = WebDriverWait(context.driver, 10).until(
        EC.element_to_be_clickable((By.ID, "confirm-delete"))
    )
    confirm_button.click()
    time.sleep(1)

@then('the product "{product_name}" should not appear in the list')
def step_impl(context, product_name):
    """Verify product does not appear in list"""
    page_text = context.driver.find_element(By.TAG_NAME, "body").text
    assert product_name not in page_text

@when('I click the "List All Products" button')
def step_impl(context):
    """Click list all products button"""
    list_button = context.driver.find_element(By.ID, "list-all-button")
    list_button.click()
    time.sleep(1)

@then('I should see all products in the list')
def step_impl(context):
    """Verify all products are shown"""
    rows = context.driver.find_elements(By.CSS_SELECTOR, "tbody tr")
    assert len(rows) > 0

@then('the list should contain "{product_name}"')
def step_impl(context, product_name):
    """Verify product is in the list"""
    page_text = context.driver.find_element(By.TAG_NAME, "body").text
    assert product_name in page_text

@then('the list should not contain "{product_name}"')
def step_impl(context, product_name):
    """Verify product is not in the list"""
    page_text = context.driver.find_element(By.TAG_NAME, "body").text
    assert product_name not in page_text

@when('I enter "{search_term}" in the search field')
def step_impl(context, search_term):
    """Enter search term in search field"""
    search_field = WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.ID, "search"))
    )
    search_field.clear()
    search_field.send_keys(search_term)

@when('I click the "Search" button')
def step_impl(context):
    """Click search button"""
    search_button = context.driver.find_element(By.ID, "search-button")
    search_button.click()
    time.sleep(1)

@then('I should see only products containing "{search_term}"')
def step_impl(context, search_term):
    """Verify filtered results contain search term"""
    rows = context.driver.find_elements(By.CSS_SELECTOR, "tbody tr")
    for row in rows:
        assert search_term in row.text

@when('I select category "{category}" from the filter dropdown')
def step_impl(context, category):
    """Select category from filter dropdown"""
    category_dropdown = WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.ID, "category-filter"))
    )
    category_dropdown.send_keys(category)

@then('I should see only products in category "{category}"')
def step_impl(context, category):
    """Verify filtered results have correct category"""
    rows = context.driver.find_elements(By.CSS_SELECTOR, "tbody tr")
    for row in rows:
        assert category in row.text

@when('I select "{availability}" from the availability filter')
def step_impl(context, availability):
    """Select availability from filter dropdown"""
    availability_dropdown = WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.ID, "availability-filter"))
    )
    availability_dropdown.send_keys(availability)

@then('I should see only available products')
def step_impl(context):
    """Verify only available products are shown"""
    rows = context.driver.find_elements(By.CSS_SELECTOR, "tbody tr")
    for row in rows:
        assert "Available" in row.text