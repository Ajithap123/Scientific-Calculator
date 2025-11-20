import math as m
import numpy as np
import sympy as sp
import time as t
import sys
print(" 1- Logarithm\n 2- Decimal Conversion \n 3- Pythagoreas Theorem and trignometric values"
      ,"\n 4- Quadratic Equation \n 5- Equation Solver\n 6- Permutation provider \n 7- Combination provider \n 8- Matrix \n 9- Definite Integral ")
x=int(input("Enter The Function You want to process,(Select between 1-9): "))


if x==1:
    print("Your logarithm calculator is here:")
    y=int(input("Enter the Base: "))
    z=int(input("Enter the Variable: "))
    print("The Value of the Logarithm is: ", m.log(z,y))

elif x==2:
    text="Decimal conversion is the process of converting a number from one base system to another, like converting a binary number to decimal.","\nThe decimal system, which we use daily, has a base of 10, while other systems like binary (base 2), octal (base 8), and hexadecimal (base 16) use different bases."
    for ch in text:
        print(ch,end="",flush=True)
        t.sleep(0.1)
    num = int(input("Enter a decimal number: "))
    binary_value = bin(num)[2:]      
    hex_value = hex(num)[2:].upper() 
    oct_value = oct(num)[2:]        

    print("Binary      =", binary_value)
    print("Hexadecimal =", hex_value)
    print("Octal       =", oct_value)

    

elif x==3:
    p1=int(input("Enter Your Opposite: "))
    p2=int(input("Enter Your Adjacent: "))
    p3=m.sqrt((p1)**2+(p2)**2)
    print("Your Hypotenuse is: ",p3)
    print("Sine of the Triangle is: ",x,"/",y)
    print("Cosine of the Triangle is: ",x,"/",y)
    print("Tan of the Triangle is: ",x,"/",y)

elif x==4:
    
    a=int(input("Enter the Co efficient a: "))
    b=int(input("Enter the Co efficient b: "))
    c=int(input("Enter the Co efficient c: "))
    print("The Two answers are",(-b+m.sqrt(b**2-4*a*c))/2*a,(-b-m.sqrt(b**2-4*a*c))/2*a)
    
elif x==5:
    print("Consider the format A*x + B*y = C and D*x + E*y = F")
    e1 = int(input("Enter A in the given format: "))
    e2 = int(input("Enter B in the given format: "))
    e3 = int(input("Enter C in the given format: "))
    e4 = int(input("Enter D in the given format: "))
    e5 = int(input("Enter E in the given format: "))
    e6 = int(input("Enter F in the given format: "))
    A = np.array([[e1, e2],
                  [e4,e5]])
    B = np.array([e3,e6])
    solution = np.linalg.solve(A, B)
    e7, e8 = solution
    print("x =", e7)
    print("y =", e8)
    
elif x==6:
    print("Consider the format nPr")
    n1=int(input("Enter your N: "))
    n2=int(input("Enter Your P: "))
    print(m.perm(n1,n2))
    
elif x==7:
    print("Consider the format nCr")
    c1=int(input("Enter your N: "))
    c2=int(input("Enter your R: "))
    print(m.comb(c1,c2))

elif x==8:
    m1 = float(input("Enter m1: "))
    m2 = float(input("Enter m2: "))
    m3 = float(input("Enter m3: "))
    m4 = float(input("Enter m4: "))
    m5 = float(input("Enter m5: "))
    m6 = float(input("Enter m6: "))
    m7 = float(input("Enter m7: "))
    m8 = float(input("Enter m8: "))
    m9 = float(input("Enter m9: "))

    b1 = float(input("Enter b1: "))
    b2 = float(input("Enter b2: "))
    b3 = float(input("Enter b3: "))


    A = np.array([
        [m1, m2, m3],
        [m4, m5, m6],
        [m7, m8, m9]
                  ])

    B = np.array([b1, b2, b3])


    X = np.linalg.solve(A, B)

    print("Solution (x, y, z) =", X)

elif x==9:

    x = sp.symbols('x')
    expr = sp.sympify(input("Enter the expression: "))
    a = float(input("Enter lower limit: "))
    b = float(input("Enter upper limit: "))

    result = sp.integrate(expr, (x, a, b))

    print("Definite Integral =", result)


    
