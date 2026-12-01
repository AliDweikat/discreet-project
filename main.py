def AND (a,b):
    return a and b
    
def OR (a,b):
    if a + b == 0:
        return False
    else:
        return True
    
def XOR (a,b):
    if a + b == 1:
        return True
    else:
        return False
    
def NOT (a):
    if a == True:
        return False
    else: 
        return True
    
def half_adder(a,b):
    # return Sum    , Carry
    return XOR (a,b), AND (a,b)
    
def full_adder(a, b, cin):
    firstHalfAdder = half_adder(a,b)
    secondHalfAdder = half_adder(firstHalfAdder[0], cin)
    #return Sum       , Carry
    return secondHalfAdder[0], OR(firstHalfAdder[1], secondHalfAdder[1])
    
        

print(full_adder(False, False, False))