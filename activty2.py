actual_price = (float(input("please enter the actual product price")))
sales_amount = (float(input("please enter the sales amount")))
if (sales_amount > actual_price):
    amount = sales_amount - actual_price
    print ("total profit =",amount)
else:
    print("no profit!!")