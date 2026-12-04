score = float(input("enter your score : "))
while ( score > 10 or score < 0 ) :
    score = input("enter your score again : ")

def classfication(score) :
    if score >= 8.0 :
        print("Gioi")
    elif (score >= 6.5 and score < 8 ) :
        print("kha") 
    elif (score >= 5 and score < 6.5) :
        print ("TB")
    else : 
        print("Yeu")

classfication(score)

score_list = [0,5,6.5,8,10]
for i in score_list :
    classfication(i);