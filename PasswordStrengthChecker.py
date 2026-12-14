def passwordStrengthChecker(password):
    uppercase = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J',
             'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T',
             'U', 'V', 'W', 'X', 'Y', 'Z']

    lowercase = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j',
             'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't',
             'u', 'v', 'w', 'x', 'y', 'z']
    specialcharacters=["@","$","!","#","^","&","(",")","*","%",",","?","/","_",":",">","<"]
    dgits=["0","1","2","3","4","5","6","7","8","9"]
    score=0
    if(len(password)>=8):
        score+=1
    for i in range(0,len(password)):
        if(password[i] in uppercase):
            score+=1
            break
    for K in range(0,len(password)):
            if(password[K] in lowercase):
                score+=1
                break
    
    for J in range(0,len(password)):
                if(password[J] in dgits):
                    score+=1
                    break
    for L in range(0,len(password)):
                if(password[L] in specialcharacters):
                    score+=1  
                    break

    return score
password=input("enter password:")
Result=passwordStrengthChecker(password)
if(Result>=0 and Result<=2):
      print(f"score:{Result} weak password")
elif(Result>=3 and Result<=4):
      print(f"score:{Result} medium password")
elif(Result==5):
      print(f"score:{Result} strong password")
        

    
