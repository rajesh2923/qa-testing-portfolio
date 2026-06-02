# Bug Report: Checkout Field Validation

## Bug ID
BUG_SD_002

## Title
Checkout should not continue when mandatory fields are empty

## Module
Checkout

## Severity
High

## Priority
High

## Environment
Browser: Chrome  
OS: macOS  
Application: SauceDemo

## Steps to Reproduce
1. Login with standard_user
2. Add a product to cart
3. Open cart
4. Click Checkout
5. Keep First Name empty
6. Click Continue

## Expected Result
Application should show validation error for missing mandatory field.

## Actual Result
Validation error is displayed for missing first name.

## Status
Valid Behavior Documented

## Notes
This report demonstrates negative testing and validation testing documentation.
