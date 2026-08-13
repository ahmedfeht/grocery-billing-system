# Billing functions for Grocery Billing System

def calculate_subtotal(price, quantity):
    return price * quantity


def calculate_discount(subtotal):
    if subtotal >= 100:
        return subtotal * 0.10
    return 0


def calculate_tax(amount):
    return amount * 0.06


def calculate_final_total(subtotal, discount, tax):
    return subtotal - discount + tax