#This code snippet demonstrates how to convert a string representation of a number into an integer in Python.
age= "19"
age= int(age)
print(age)
print(type(age))

#Converting an integer to a float
number= 10
number= float(number)
print(number)
print(type(number))

#Simple Shopping Calculator
product_name = input("Enter the product name: ")
product_price = float(input("Enter the product price: "))
quantity_purchased= int(input("Enter the quantity purchased: "))
total_cost= product_price * quantity_purchased
print("\nProduct Name:", product_name)
print("Product Price:", product_price)
print("Quantity Purchased:", quantity_purchased)
print("Total Cost:", total_cost)
