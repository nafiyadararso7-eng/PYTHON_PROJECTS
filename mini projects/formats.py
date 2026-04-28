# format specifier
price1=3.1456
price2=-99.678
price3=46.45987649
#this one is to add decimal point precision
print(f"price 1 is $ {price1:.2f}")
print(f"price 2 is $ {price2:.2f}")
print(f"price 3 is $ {price3:.2f}")
#
print(f"price 1 is $ {price1:10}")
print(f"price 2 is $ {price2:10}")
print(f"price 3 is $ {price3:10}")
#left justified
print(f"price 1 is $ {price1:>10}")
print(f"price 2 is $ {price2:>10}")
print(f"price 3 is $ {price3:>10}")
#right justified
print(f"price 1 is $ {price1:<10}")
print(f"price 2 is $ {price2:<10}")
print(f"price 3 is $ {price3:<10}")