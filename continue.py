#using continue statement in python

for i in range(1,30):
   
    if(i == 10):#when i is equal to 10, the continue statement will skip the rest of the code in the loop for that iteration and move on to the next iteration of the loop. This means that when i is 10, it will not print anything and will continue to the next value of i in the range.
        continue

    if(i %2 == 0):
            print(i)

print("Loop is terminated at i =", i)