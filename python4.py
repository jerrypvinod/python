# this is to remove duplicate elenest in a list
# get the list from the user 
#create another lsit and add the elements from the original lsit if the element is no there already

print("Starting from the insertion of list")
a=[]
n= int(input(" enter the total number of elemenst in the list "))
for i in range(n):
    num=int(input())
    a.append(num)
duplicate = []
for i in range(n):
    if a[i] not  in duplicate :
        duplicate.append(a[i])
print( f" the array without the duplicate elements is ")
print(duplicate)
