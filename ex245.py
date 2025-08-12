list1=[1,2,3]
list2=[0,5,6]
newlist=[]
for a,i in zip(list1,list2):
    newlist.append(int(f"{a}{i}"))
print(newlist)
