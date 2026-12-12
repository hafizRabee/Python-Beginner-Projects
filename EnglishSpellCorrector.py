from textblob import TextBlob
text=input("enter text:")
correct=TextBlob(text).correct()
print(f"corrected:{correct},original:{text}")
corrected=correct.split(" ")
original=text.split(" ")
found=0
length=len(original)

for i in range(0,length):
    if(original[i]!=corrected[i]):
        found+=1
        print(f"changes:{original[i]}=>{corrected[i]}",end="\n")
if(found==0):
    print("no spelling mistake found")
else:
   print(f"total correction:{found}")

        
