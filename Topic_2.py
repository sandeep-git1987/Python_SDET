import re


s= r"(This is what my life means to the others!!!)"

r= "This is what my \n\t life \nmeans to the others!!!"

p=''' 
This is what my \n\t life \nmeans to the others!!! But this is how a man's life is supposed to be.*
SandeepHahaHaHaHa
A foolish decision
CAN TURN THE LIFE UPSIDE DOWN 100 times @
'''

pattern= re.compile(r'^\s')

matches= pattern.finditer(p)

for match in matches:
    print(match)
