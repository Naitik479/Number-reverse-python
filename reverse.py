print("hello world")
x = int(input( "enter your number"))

r = []
while(x>=10):
    p = x%10
    x = int(x/10)
    r.append(p)
    
r.append(x)
for i in range (0,len(r)):
    print(r[i] , end= "")
