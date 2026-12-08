# --BASICS USING FUNCTION--

a=[11,208,3,34]
# Reverse Big -> Small
b=sorted(a, reverse=True)
# Sort Small -> Big
c=sorted(a)

print(b)
print(a)
print(c)


x=[9,67,54,2]
# Sort Original List
x.sort()
print(x)

y=[6,7,6,45,6,8]
# Remove Duplicate
s=set(y)
# Count Occurance
cnt=y.count(6)
# Sum of all
add=sum(y)
print(s)
print(cnt)
print(add)
print(max(y),min(y))


m=[8,9,10,11]
# Reverse using slicing
# r=m[::-1]

# Reverse easy using reverse function In-Place
m.reverse()
print(m)

# Reverse in loop
#for i in reversed(m):
#    print(i)

# Slice the characters
sl=slice(2,5)
print(m[sl])


s1="Hello"
# Print length of String
print(len(s1), end=" ")  # Remove Line Break for put break use : end="\n"
# Print Reverse of the String
rev=s1[::-1]
# Print the Slicing position value
slice=s1[2:4]
print(slice)
print(rev)


s2="i purple"
s3="You"
# String Concatenate
print(s2+" ",s3)
# String into lower 
print(s2.upper())


e=[5,6,7,8]
# Take value + Index
for i,v in enumerate(e):
    print(i,v)
# Print Values stored in e
for i in range(len(e)):
    print(e[i])

# In & Not In
x1=10
if x1 in e:
    print(x1)
if x1 not in e:
    print("Not Present")

# Getting Dic Values
d={"a":1,"b":2,"c":3}
# By Converting into list
#l=list(d.values())
#print(l)

# Printing only keys using loop
for k in d.keys():
    print(k)

# getting a single value using it's key 
print(d.get("a"))

# Get both values keys at once
for k,v in d.items():
    print(k,v)
