def apply_discount(price,discount):
    if not isinstance(price,(int,float)):
        return "The price should be a number"
    
    if not isinstance(discount,(int,float)):
        return "The discount should be a number"

    if price <=0:
        return "The price should be greater than 0"

    if discount not in range(0,101):
        return "The discount should be between 0 and 100"

    return price - ((discount/100) * price)

# Examples
print(apply_discount("a",4))
print(apply_discount(5,"b"))
print(apply_discount(-4,55))
print(apply_discount(44,-4))
print(apply_discount(100,20))
print(apply_discount(200,50))
print(apply_discount(50,0))
print(apply_discount(40,100))
print(apply_discount(74.5,20.0))
