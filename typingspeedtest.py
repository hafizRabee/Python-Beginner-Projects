import time
from faker import Faker
fake = Faker()
while True:
    sente = fake.sentence().split()
    print(f"{" ".join(sente)}")

    enter=input("press enter:")
    starttime=time.time()
    sentence=input("enter sentence:").split()
    length=len(sentence)
    correctedwords=[]
    endtime=time.time()
    totaltime=endtime-starttime
    for i in range(min(length,len(sente))):
       if(sentence[i]==sente[i]):
          correctedwords.append(sentence[i])
    Accuracy=(len(correctedwords)/len(sente))*100
    if totaltime <= 0.1:
      print("Time is too short to calculate!")
      continue
    WordsPerMinute=(length/totaltime)*60
    
    if(WordsPerMinute<=20):
      print(f"rating:beginner")
    
    elif(WordsPerMinute>20 and WordsPerMinute<=40):
      print(f"rating:intermediate")
    
    elif(WordsPerMinute>40):
     print(f"rating:fast")
    
    print(f"word per minute:{WordsPerMinute:.2f}")
    print(f"time:{totaltime:.2f}")
    print(f"Accuracy:{Accuracy:.2f}%")
    
    while True:
        again = input("you want to play again? enter yes or no: ").strip().lower()
        if again in ("yes", "no"):
            break
        print("Please enter only 'yes' or 'no'.")

    if again == "no":
        break






