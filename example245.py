mylist=[1,2,3]
yourlist=[4,5,6]
newlist=[]
for a,i in zip(mylist,yourlist):
    newlist.append(int(f"{a}{i}"))
print(newlist)