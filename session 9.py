try:
    fd = open("text.txt")
    print("file opened successfully")
    content = fd.read()
    print(content)
    fd.close()
    print("file closed successfully")
except FileNotFoundError:
    print("file not found")

try:
    with open("text.txt") as fd:
        print("file opened successfully")
        content = fd.read()
        print(content)
        print("file closed successfully")
except FileNotFoundError:
        print("file not found")

#a safer way is to read the file line by line
with open("text.txt") as fd:
    for line in fd:
        line=line.upper()
        print(line.strip())

    #random example
    import random
    result = 0
    for i in range(100):
        result += random.randint(-10,10)
    print(result)

    #function example
    def greeting(name):
        """

        print out a bunch of greetings in different languages
        :param name: the name of the person  to greet
        :return:
        """
        print("hello",name)
        print("HOLA",name)
        print("bonjur",name)
        print("zdarova",name)
        print("privet",name)

    for i in range(10):
        greeting("John")
        print("i can take brek")


#function example
def add_numbers(a,b,c=0):
    """
    Adds 2 or 3 numbers
    :param a:first number
    :param b:second number
    :param c:third number
    :return: result of addition of two/three numbers
   """
    return a + b + c

print(add_numbers(1,2,3))
print(add_numbers(5,7))

#a function can call itself a recursive function
def factorial(n):
    """
    calculates the factorial of n
    :param n:
    :return: factorial result
   """
    result = 1
    for i in range(1,n+1):
        result *= i
        return result

def rec_factorial(n):
    if n == 1:
        return 1
    return n * rec_factorial(n-1)

print(factorial(6))
print(rec_factorial(6))

#functions can call other functions
def bond_greeting(first,last, lang="en"):
    """
    does the bond greeting
    :param first:first name
    :param last:last name
    :return: the greeting
    """
    if lang =="en":
        return english_greeting(first,last)
    elif lang =="fr":
        return french_greeting(first,last)
def english_greeting(first,last):
    return f"the name if: {last},{first} {last}"
def french_greeting(first,last):
    return f"je mappelle: Le{last},{first} LE{last}"
print(bond_greeting("James","Jack"))
print(bond_greeting("James","Jack",lang="fr"))

#list example
a=[] #simplest list
print(a)
a=[1,2,3,19]
print(a)
a=[-7.1,None,["Bob","Jack"], True, 1000]
print(a)
print(len(a))

print(a[2])
a[2]="Now i change the list"
print(a)
print(a[::-1])
#slice to only get: None, True!
print(a[1:4:2])
#slice to only get: 'Now i change the list', -7.1!
print(a[2::-2])

a1=[1,2,3]
a2=[4,5,6]
print(a1+a2+a1)#you can add lists, multiply list by an integer
for elem in a1+a2:#you can do a for to get item from the list
    print(elem)

#lists methods
a=[1,2,3]
a.append(27)#adds one item to the list
print(a)
b=["BOB"]*4
a.extend(b)#adds one list at the end, same as a+b
print(a)

#pop removes by position
x=a.pop(3)
print(x)
print(a)

a.remove(3)
print(a)
while True:
 try:
    a.remove("BOB")
 except ValueError:
    break

print(a)


