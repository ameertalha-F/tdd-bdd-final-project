Feature: Product Management UI
  As an administrator
  I want to manage products in the catalog
  So that I can keep the product inventory up to date

  Background:
    Given the following products exist in the system:
      | name           | description                    | price | available | category   |
      | Gaming Laptop  | High-performance gaming laptop | 1200.00 | True    | TOOLS      |
      | Office Laptop  | Standard office laptop         | 800.00  | True    | TOOLS      |
      | T-Shirt        | Cotton t-shirt                 | 19.99   | True    | CLOTHS     |
      | Smartphone     | Latest smartphone              | 699.99  | True    | TOOLS      |
      | Apple          | Fresh red apple                | 0.99    | True    | FOOD       |
      | Banana         | Organic banana                 | 0.50    | True    | FOOD       |
      | Out of Stock   | Temporarily unavailable        | 50.00   | False   | CLOTHS     |
      | Vintage Chair  | Antique wooden chair           | 150.00  | True    | HOUSEWARES |

  Scenario: Read a Product
    Given I am on the product management page
    When I click on the "View" button for product "Gaming Laptop"
    Then I should see the product details for "Gaming Laptop"
    And the product price should be "$1200.00"
    And the product category should be "TOOLS"
    And the product availability should be "Available"

  Scenario: Update a Product
    Given I am on the product management page
    When I click on the "Edit" button for product "T-Shirt"
    And I change the name to "Premium T-Shirt"
    And I change the price to "29.99"
    And I change the category to "CLOTHS"
    And I click the "Update" button
    Then I should see "Product updated successfully"
    And the product "Premium T-Shirt" should appear in the list
    And the product price should be "$29.99"

  Scenario: Delete a Product
    Given I am on the product management page
    When I click on the "Delete" button for product "Banana"
    And I confirm the deletion
    Then I should see "Product deleted successfully"
    And the product "Banana" should not appear in the list

  Scenario: List All Products
    Given I am on the product management page
    When I click the "List All Products" button
    Then I should see all products in the list
    And the list should contain "Gaming Laptop"
    And the list should contain "Office Laptop"
    And the list should contain "T-Shirt"
    And the list should contain "Smartphone"
    And the list should contain "Apple"
    And the list should contain "Banana"
    And the list should contain "Out of Stock"
    And the list should contain "Vintage Chair"

  Scenario: Search Products by Name
    Given I am on the product management page
    When I enter "Laptop" in the search field
    And I click the "Search" button
    Then I should see only products containing "Laptop"
    And the list should contain "Gaming Laptop"
    And the list should contain "Office Laptop"
    And the list should not contain "T-Shirt"
    And the list should not contain "Apple"

  Scenario: Search Products by Category
    Given I am on the product management page
    When I select category "FOOD" from the filter dropdown
    And I click the "Search" button
    Then I should see only products in category "FOOD"
    And the list should contain "Apple"
    And the list should contain "Banana"
    And the list should not contain "T-Shirt"
    And the list should not contain "Gaming Laptop"

  Scenario: Search Products by Availability
    Given I am on the product management page
    When I select "Available" from the availability filter
    And I click the "Search" button
    Then I should see only available products
    And the list should contain "Gaming Laptop"
    And the list should contain "T-Shirt"
    And the list should not contain "Out of Stock"