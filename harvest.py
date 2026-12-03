field1 = 120 
field2 = 145 
field3 = 160 
field4 = 180 
field5 = 200
total = field1 + field2 + field3 + field4 + field5
print(total)
average = (field1 + field2 + field3 + field4 + field5) // 5
print(average)
price_per_kg = 15 
earnings = total * price_per_kg
print("Total earning    : Rs." , earnings)
numberofbags = (total)// 25
print(numberofbags)
leftoverrice = (total)% 25
print(leftoverrice)
last_year = 500
print( "Better than last year?  :", total >= last_year)
print( "Same as last year?  :", total == last_year)
print( "At least as good?  :", total >= last_year)
total += 30 
print("After seed reserve :", total, "kg")
total -= 15 
print("After seed reserve :", total, "kg")
bags = total // 25 
print("Final bags packed :", bags)
