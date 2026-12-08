a = "hello python"
b=a.upper()

#in python the indexing starts with 0
#to find the index of particular letter use s_name.find

print(a.find('l'))


print(a.find('y'))

print(a.find('Y')) #returns -1 since there is no capital y
#for a string it return 
print(a.find('python'))

#for replacing a string use s_name("old","new")
print(a.replace("python","java"))

#for check where the string exits

print('python' in a)#will return true/false

print(a)
print(b)