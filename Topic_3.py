# Reversing a String
def revString(str):
    print(str[::-1])
    print(str.lower())


# Largest number in a list
def largestNum(lst):
    if len(lst)>0:
        max= lst[0]
        count=0
        for num in lst:
            count+=1
            if num>max:
                max=num

# Second largest number in a list
def secondLargestNum(lst):
    if len(lst)>2:
        first=second=float('-inf')
        for num in lst:
            if num > first:
                second=first
                first=num
            elif first>num>second:
                second=num
        print(first,second)

# Count vowels in a String
def vows(str):
    vow=['a','e','i','o','u']
    count=0
    for vo in str:
        if vo in vow:
            count +=1
    print(count)

# Count of each vowel in a String
def strVowel(str):
    vow=['a','e','i','o','u']
    a={}
    for vo in str:
        if vo in vow:
            if vo in a.keys():
                a[vo]= a.get(vo)+1
            else:
                a[vo]=1
    print(a)

second= float('-inf')
print(second)