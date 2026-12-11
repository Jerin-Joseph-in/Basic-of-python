name = ["john","nan","rom","unni"]
print(name)
print(name[0])

print(name[-1])#last name

name[0]="james"
print(name)
 #appending to end of list
name.append("johns")
print(name)

print(name[0:3:1])#start,stop,step
#excluding the stop index

#reverse printing
print(name[3:0:-1])

print(name)

#adding to a particular index
name.insert(0,"varun")
name.insert(3,"raashi")
print(name)

#removing
name.remove("nan")
print(name)

#clear
# name.clear()
# print(name)

#length
print(len(name))