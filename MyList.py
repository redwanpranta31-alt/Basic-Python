li = [1,2,3,4]
print(li)
print(type(li))
li[2]= 10
print(li)
print(li[1])

#another example
lis = ["pranta", "azom", "jitu", "mahfuz"]
print(lis)
lis[0] = "afsar"
print(lis)
print(lis[2])
lis.append("pranta")
print(lis)
lis.insert(2,"akib")
print(lis)


#another example
num =[1,2,3,4,5,6,7,8,9]
print(num)
print(num[6])
num[6] = 15
print(num)
print(num[6])
num.append("azom")
print(num)
num.insert(4,"akib")
print(num)

#New Example with remove

fruits =["apple","bannana","orrange", "mango"]
print(fruits)
print(fruits[3])
fruits[3] = "azom"
print(fruits)
fruits.append("jitu")
print(fruits)
fruits.insert(1,"mahfuz")
print(fruits)
fruits.remove("azom")
print(fruits)
fruits.pop(0)
print(fruits)
fruits.pop()
print(fruits)
del fruits[2]
print(fruits)
fruits.clear()
print(fruits)

#Another Example of remove

sports = ["cricket","football","tennis","hockey" ]

print(sports)

sports.remove("football")
print(sports)
sports.pop(1)
print(sports)
del sports[1]
print(sports)
sports.clear()
print(sports)