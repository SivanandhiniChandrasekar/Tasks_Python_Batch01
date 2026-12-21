Abstraction – Python OOP Practical Task

Task: Payment Management System

Concept: Abstraction using Abstract Classes and Abstract Methods.
1. Scenario
You are developing a payment management system for an e-commerce application.

The application supports multiple payment methods:
    1. Credit Card Payment
    2. UPI Payment
    3. Cash on Delivery
Every payment method must follow a common structure, but the actual payment processing logic will differ.

Instead of allowing every developer to create payment classes with different method names and structures, create a common blueprint using Abstraction.

2. Requirements
Task 1: Create an Abstract Class – Payment
Create an abstract class named Payment.

It should contain:
    - payment_id
    - amount
Abstract methods:
    - validate_payment()
    - process_payment()
    - generate_receipt()
Condition: Objects of the Payment class should not be created directly.


Task 2: Create Child Classes
Create three child classes:

1. CreditCardPayment
    - Accept card holder name and card number.
    - Validate whether the card number is valid.
    - Process the payment.
    - Generate payment receipt.
2. UPIPayment
    - Accept UPI ID.
    - Validate the UPI ID.
    - Process the payment.
    - Generate payment receipt.
3. CashOnDelivery
    - Accept delivery address.
    - Validate the delivery address.
    - Confirm the COD order.
    - Generate payment receipt.

Task 3: Implement Payment Execution
Create a method that accepts any payment object and executes the following operations:
    1. Validate payment.
    2. Process payment.
    3. Generate receipt.

The method should work with all three payment types without knowing their internal implementation.
3. Expected Output
----- CREDIT CARD PAYMENT -----
Payment ID: 101
Amount: 2500
Validating card details...
Card validation successful!
Processing credit card payment...
Payment successful!
Generating receipt...

----- UPI PAYMENT -----
Payment ID: 102
Amount: 1500
Validating UPI ID...
UPI validation successful!
Processing UPI payment...
Payment successful!
Generating receipt...

----- CASH ON DELIVERY -----
Payment ID: 103
Amount: 3000
Validating delivery address...
Address validation successful!
Confirming COD order...
COD order confirmed!
Generating receipt...

4. Bonus Challenge
Extend the payment system with the following requirements:
- Add NetBankingPayment.
- Add a common method payment_status() in the parent class.
- Maintain a class variable total_transactions.
- Prevent payment processing if the amount is zero or negative.
- Maintain a list of successful transactions.
Condition: You should not modify the main payment execution method when adding a new payment type.