# int type
x = 3
print(x)
print(type(x))

#String type
y = "Azom"
print("My friend name is",y)
print(type(y))

#Bool type

k = True
print(k)
print(type(k))

m = 5
h = 6
print(m>h)
print("total number is", m+h)


#Binary type data(Byte)

PrantaList=[1,2,3,4,5,6,7]

R= bytes(PrantaList)
print(type(R))

#Binary (ByteArray)

PrantaList=[1,2,3,4,5,6,7]
R1 = bytearray(PrantaList)
R1[2] = 200
print(R1[2])

#NoneType(Its written for null value, 0,false is not none type)

U = None;
print(type(U))

#List type

Rd = ["redwan","azom","jitu"]
Rd[2] = "akib"
print(Rd)
print(type(Rd))
#Tuple

Az = (1,2,3)
print(Az)
print(type(Az))

#range

ran = range(10)

print(ran)
for i in ran:
    print(i)