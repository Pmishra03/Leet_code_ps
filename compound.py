def CI(P,R,T):

    A = P*(pow((1 + R / 100), T))
    CI = A - P # compound
    print ("Compound Interest is:",CI)

P = int(input("Enter your amount: "))
R= int(input("Enter your rate: "))
T = int(input("Enter your time: "))
#A = int(input("Enter your amount"))

CI(P,R,T)
   
    