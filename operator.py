#arethematic operators: + , -, *, /, %, //, **

num1 = 200
num2 = 610

sum = num1 + num2 #700
sub = num1 - num2 #-300
mul = num1 * num2 #100000
div = num2 / num1 #2.5
mod = num2 % num1 #100 #remainder
print("Sum: ", sum)
print("Subtraction: ", sub)
print("Multiplication: ", mul)
print("Division: ", div)
print("Modulus: ", mod)

floor = num2 // num1 #2
print("Floor Division: ", floor)

square = num1 ** 2 #num1 power 2
print("Square: ", square)




#--------------------------------------------
#assignment operators: =, +=, -=, *=, /=, //=, %=, **=
num2 = 500
print(num2)

num2 += 300
print(num2)

#num2 =-300
num2 -= 300
print(num2)

num2 *= 3
print(num2) #1500

#div = (num2 /= 500)
num2 //= 500
print(num2)

#num2 %=500
#print(num2) #0




#------------------------------------------
#comparison operators: >, <, ==, >=, <=, !=
n1 = 500
n2 = 600

print(n1 > n2)
print(n1< n2)
print(n1 == n2)
print(n1 >= n2)
print(n1 <= n2)
print(n1!=n2)

#------------------------------------------
#logical operators: and, or, not
num1 = 20
num2 = 30
num3 = 25
num4 = 15

#1 and 1 = 1
#1 and  0 = 0
#0 and 1 = 0
#0 and 0 = 0
print(num1 < num2 and num3>num4) #T and T = T
print(num1 < num2 and num3==num4)# T and F = F
print(num1 > num2 and num3>num4) #F and T = F
print(num1 > num2 and num3==num4)# F and F = F


#1 or 1 = 1
#1 or 0 = 1
#0 or 1 = 1
#0 or 0 = 0
print("-------------------")
print(num1 < num2 or num3>num4)
print(num1 < num2 or num3==num4)
print(num1 > num2 or num3 > num4)
print(num1 > num2 or num3 < num4)



#--------------------------------------------------
num1 = 10
num2 = 20
print(num1<num2)
print(not(num1<num2))
print("--------------")
print(num1>num2)
print(not(num1>num2))


#-----------------------------------------
# 3 = 011
# 4 = 100
# 5 = 101

num1 = 4   # 100
num2 = 5   # 101             #100 #4  #101 #5
print("Bitwise AND: ", num1 & num2)
print("Bitwise OR  : ", num1 | num2)

num3 = 8              #= 1000
num4 = 10             #= 1010       #1000 #8  #1010 #10
print("Bitwise AND :", num3 & num4)   
print("Bitwise OR  :", num3 | num4)
print("Bitwise XOR :", num3 ^ num4)   #XOR #8 #1000 #10 #1010 = 0010 #2
#1 xor 1 = 0
#0 xor 0 = 0
#1 xor 0 = 1
#0 xor 1 = 1

#15 = 1111 
#5 = 0101
#10 = 1010
