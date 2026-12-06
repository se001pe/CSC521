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
        num = int(input("Enter another number: "))
    return num

def verify_exp(e,phi):
    while e <= 1 or e >= phi or math.gcd(e,phi) != 1:
        print ("Input error. Exponent should be greater than 1 and less than phiN.")
        e = int(input("Enter another exponent: "))
    print ("Exponent Accepted!\nExponent: "+ str(e))
    return e

def verify_msg(m,n):
    while m < 0 or m >= n:
        print ("Input error. Message should be greater than or equal to 0 and less than n")
        m = int(input("Enter another message: "))
    print ("Message Accepted!\nMessage: " + str(m))
    return m
    
def modPower(e, phi):
    result = 1
    d = (e * result) % phi
    while d != 1:
        result += 1
        d = (e * result) % phi
    return result

def rsaEncrypt(m, e, d, n):
    cipher = (m ** e) % n
    plain = (cipher ** d) % n
    return cipher, plain

######################## MAIN #########################
cont = ""
while cont != "n":
    p_num = int(input("Enter a prime number between 3 and 31: "))
    p_num = verifyPrime(p_num)
    q_num = int(input("Enter another prime number between 3 and 31: "))
    q_num = verifyPrime(q_num)
    print ("P: " + str(p_num))
    print ("Q: " + str(q_num))
    n = p_num * q_num
    phiN = (p_num - 1) * (q_num - 1)
    exponent = int(input("Enter an exponent that meets the requirement: 1 < exponent < phiN: "))
    exponent = verify_exp(exponent,phiN)
    message = int(input("Enter a message to encrypt that meets the requirement: 0 <= message < n: "))
    message = verify_msg(message,n)
    d = modPower(exponent, phiN)
    print ("Public Key: (" + str(n) + ", " + str(exponent) + ")")
    print ("Private Key: (" + str(n) + ", " + str(d) + ")")
    print ("Encrypted Message: " + str(rsaEncrypt(message, exponent,d,n)[0]))
    print ("Decrypted Message: " + str(rsaEncrypt(message, exponent,d,n)[1]))
    cont = input("Do you want to encrypt another message? (n to stop): ")
