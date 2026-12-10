def secondlargestfinder(list=[]):
  length=len(list)
  if(length==0):
    return "None"
  else:
    list.sort()
    largest=list[0]
    
    li=[]
    for i in range(1,length):
      if(list[i]>largest):
        largest=list[i]
        li.append(list[i-1])
  
  length2=len(li)
  if(length2==0):
    return "None"
  else:
   larger=li[0]
   for k in range(1,length2):
     if(li[k]>larger):
       larger=li[k]
   return larger

secondlargest=secondlargestfinder([9, 2, 9, 5, 2])

print(secondlargest)
secondlargestfinder([9, 2, 9, 5, 2])

