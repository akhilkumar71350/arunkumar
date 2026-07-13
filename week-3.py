from timeit import default_timer as t

def linearsearch(s1,key):
    n=len(s1)
    
    for a in range((0,n)):
        if s1[a]==key:
            return a
    return -1
    
s1=[1,3,5,4,7,9]
print("give list is",s1)

key=int(input("enter key to be searched :"))

start=t()
pos=linearsearch(s1, key)

if pos ==-1:
    print("element not found : unsuccessfull search")
else:
    print("element found : successfull search")

end=t()
et=(end-start)*1000000
print(f"execution time ={et:.2f} microsecounds")

import matplotlib_pyplot as p 
p.title("linear search-graph for asymptotic notation")
p.xlabel("input size")
p.ylabel("steps")

x = list(range(1,100))
y1 = [y for y in x]
y2 = [1 for y in x]
p.plot(x,y1,'r',label='0(n)-worst/average case')
p.plot(x,y2,'b',label='0(1)-best case')
p.legend()
p.show()