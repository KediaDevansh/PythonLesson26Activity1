input("Set A bit - or turns it on. Press Enter")
print("10 = ",bin(10)[2:])
print("5|7 = ",5|7, " Binary: ",bin(5|7)[2:])
input("Zero A bit - And Turns it off. Press Enter")
print("2 = ",bin(2)[2:])
print("2&3 = ",2&3," Binary: ",bin(2&3)[2:])
n = int(input("Enter A Number"))
g = input("Is your number a power of 2(yes/no)?")
input("Power of 2 - only one bit is on.Press Enter")
if n>0 & (n&(n-1))==0:
    print("Number: ",n," Binary: ",bin(n)[2:]," It is power of 2. Your Guess: ",g)
else:
    print("Number: ",n," Binary: ",bin(n)[2:]," It is not power of 2. Your Guess: ",g)
