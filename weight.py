#sample exercise

wp = int(input(" enter the weight :"))

a = input("given weight is in (K)g or (L)bs :")

if a == 'K':
    l = wp *  2.20462
    print("weight in pounds:",l)
elif a == 'l':
    k = wp / 2.20462
    print("weight in kg :",k)

print("yehhh")
