def snakecase(n):
  snakecase=[]
  for i in n:
    if(not(i.isupper())):
      snakecase.append(i)
    elif(i.isupper()):
      snakecase.append("_")
      snakecase.append(i.lower())
  return "".join(snakecase)
n=input("enter:")
result=snakecase(n)
print(result)
    
    