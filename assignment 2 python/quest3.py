#Armstrong number
num = int(input("Enter a number: "))

temp = num
digits = len(str(num))
sum1 = 0

while temp > 0:
    rem = temp % 10
    sum1 += rem ** digits
    temp //= 10

if sum1 == num:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")