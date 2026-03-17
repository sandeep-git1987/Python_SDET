'''
Topics

Variables, Loops, Functions
Lists, Dicts, Tuples
Exception Handling
Virtual Environments

'''
import numpy as np
from functools import reduce

a=10

def variable():
    tp= ('hello',123,True,12.33,'hello')
    ls=['hello',123,True,12.33,'hello']
    s= ['hello',123,123,123]

def loops():
    word=''
    for i in range(0,5):
        for j in range(0,i+1):
            if j>1:
                word= str(j)+' - world'
                break
        
        print(word)

def arrays():

    ls1=[1,2,3,4]
    ls2=[4,5,6,7]
    ls3= ls1+ls2
    ls2.append(ls1)
    # print(ls3)
    # print(ls2)

    # ls1.pop(1) #removes element 1 i.e. 2 from the list ls1
    # ls1.remove(1) #removes element 1 i.e. 2 from the list ls1
    # ls1.reverse() # reverses the elements from a list
    print(ls1[-1::])

def twoDimensional():
      arr1=np.array([[1,3,4],[5,6,7]])

      arr2=np.array([[10,20,30],[10,100,1000]])


def listConprehension():
    ls= [2,3,4]
    ls1= [num**2 for num in ls]
    
    val= ['hello', 'world!','You','are','beautiful']
    cal= [word+'*** \n ***'for word in val if word=='hello']
    print(cal)

    a= [[x,y] for x in range(4) for y in range(2)]
    b= [c for row in a for c in row ]
    print(b)

def lambdaFunc():
    a= "sandeep puppala"
    m= [(1,'b',"India"),(3,'r',"Italy"),(4,'a',"Srilanka")]
    n=[1,2,3,4,5]
    b= lambda func: func.upper()
    c= lambda x: "Even" if x%2==0 else "Odd"
    d= sorted(m,key=lambda x:x[2])
    e= reduce(lambda acc,x: acc if acc>x else x,n)
    # print(c(3))
    print(e)

lambdaFunc()