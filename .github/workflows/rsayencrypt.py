import math

def isPrime(n):
    prime = True
    if n >= 2:
        for i in range(2,n):
            if n % i == 0:
                prime = False
                break
    else:
        prime = False
    return prime

def verifyPrime(num,p,e):
    if num < 3 or num > 31 or not isPrime(num) or math.gcd(e,p) != 1:
        print ("Input error. Chosen number should be a prime number between 3 and 31.")

def rsaEncrypt(num, p, e):
    


cont = ""
while cont != "no":
    p_num = int(input("Enter a prime number between 3 and 31: "))
    p_num = verifyPrime(p_num)
    q_num = int(input("Enter another prime number between 3 and 31: "))
    q_num = verifyPrime(q_num)
    n = p_num * q_num
    exponent = int(input("Enter an exponent that meets the requirement: 1 < exponent < phiN:"))
    message = int(input("Enter a message to encrypt that meets the requirement: 0 <= message < n: "))
    cont = input("Do you want to encrypt another message? (n to stop): ")
