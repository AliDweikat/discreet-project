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
    
def bit_extractor(num, position):
    # returns the bit in a certain position
    return (num >> position) & 1

def extractor (num):
    bites = []
    for i in range(num.bit_length()):
        bites.append( bit_extractor(num, i))
    return bites

def half_adder(a,b):
    # return Sum    , Carry
    return XOR (a,b), AND (a,b)
    
def full_adder(a, b, cin):
    firstHalfAdder = half_adder(a,b)
    secondHalfAdder = half_adder(firstHalfAdder[0], cin)
    #return Sum       , Carry
    return secondHalfAdder[0], OR(firstHalfAdder[1], secondHalfAdder[1])
    
def four_bit_adder (a,b,cin):
    num = 0
    for i in range (8): # the length of the number whic is 4 bits,,  we do a 8 for 8 bits and 4 for 4 bits what do i do do i keep it as is or case oriented
        results = full_adder(a[i], b[i], cin)
        cin = results[1]
        if results[0] == True: # if there is carry
            num = num | (1 << i) # toggles a bit deppending if its
    return num, cin # sum, carry

def eight_bit_adder (a, b, cin):
    num = 0
    for i in range (2):
        results = four_bit_adder(a, b, cin)
        cin = results[1]
        if results[0] == True:
            num = num | (1 << i) # toggles a bit deppending if its
    return num, cin # sum, carry



a = (0,0,1,0) # number 4
b = (0,0,1,0) # number 8
c = (0,0,0,0,1,1,0,0) # number 48
d = (1,1,0,0,1,0,0,0) # number 19

num = 8
# print(num.bit_length())

print(four_bit_adder (c, d, 0)[0])

#print (eight_bit_adder (c ,d ,0)[0])


