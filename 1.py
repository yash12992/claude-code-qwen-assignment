"""import pyttsx3
engine = pyttsx3.init()
engine.say("hello my name is shivang sahu")
engine.runAndWait()

print("hello")


a=10
print(type(a))
print(id(a))

for letter in 'geeksforgeeks':
    pass
print('Last Letter :', letter)     
ma="heeo"
print(ma.count("e"))


J = 1
A = 20
while (J <= 10):
    A = A + 1
    J += 1
    if (J == 4 or A > 100):
        break
print("A =", A)

v="aeiou"
d="123"
a=0
b=0
str=("hello@123 is password")
for i in str:
    if i in v:
        a=a+1
    elif i in d:
        b+=1 
print("vowels=",a)
print("digit=",b)


l=int(input("enter a no"))
u=int(input("enter a no"))
for i in range(l,u+1):
    if i%i==0:
        print(i,"prime")
    else:
        print("not")

s=0
a=[2,4,5,6,7,8]
for i in a:
    if i%2!=0:
        s=i+s
print(s)        


l=int(input("enter a no"))
for i in range(1,11):
    print(l,"x",i,"=",l*i)

b=0
u=float(input("enter a unit"))
if u<=100:
    b=u*5
elif u>100 and u<=300:
    b=u*0.5
else:
    b=u*6
b=b+200
if b>3000:
    b=b-b*0.2
print(b)   """ 


count=1
while(count<=0):
    print(count*7)
    count+=1
    if(count*7==35 or count>6):
        break
    print("count=",count)







