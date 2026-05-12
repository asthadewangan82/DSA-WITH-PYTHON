"""Armstrong number 
153 = 1^3 + 5^3 + 3^3
    = 1 + 125 + 27
    = 153
    
1634 = 1^4 + 6^4 + 3^4 + 4^4
     = 1 + 1296 + 81 + 256
     = 1634

n = 153

nod = len(str(n)) # number of digits
total = 0 

     """

n = 153 
num = n 
total = 0 
nod = len(str(n)) # number of digits
while num>0:
    id = num%10 # last digit
    total = total + id**nod
    num = num//10 # remove last digit
print(total == n)

""" TC= o(log10(n)) , SC= o(1) """
