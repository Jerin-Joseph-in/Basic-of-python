#using break statement in python

for i in range(1,30):
    if(i %2 == 0):
        print(i)
    if(i == 10):
        break # whn i==10 , break statemnet will terminate the loop,and we will move out of the loop

print("Loop is terminated at i =", i)
