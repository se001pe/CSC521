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

def verifyPrime(num):
    while num < 3 or num > 31 or not isPrime(num):
        print ("Input error. Chosen number should be a prime number between 3 and 31.")

def verify_exp(e,phiN):
    while e <= 1 or e > phiN:
        print ("Input error. Exponent should be greater than 1 and less than phiN.")
        exponent = int(input("Enter another exponent: "))
    return e

def verify_msg(m,n):
    while 
    

#ef rsaEncrypt(msg,e,n):

    


cont = ""
while cont != "no":
    p_num = int(input("Enter a prime number between 3 and 31: "))
    p_num = verifyPrime(p_num)
    q_num = int(input("Enter another prime number between 3 and 31: "))
    q_num = verifyPrime(q_num)
    print ("P: " + str(p_num))
    print ("Q: " + str(q_num))
    phiN = (p_num - 1) * (q_num - 1)
    exponent = int(input("Enter an exponent that meets the requirement: 1 < exponent < phiN: "))
    exponent = verify_exp(exponent,phiN)
    message = int(input("Enter a message to encrypt that meets the requirement: 0 <= message < n: "))
    
    cont = input("Do you want to encrypt another message? (n to stop): ")
