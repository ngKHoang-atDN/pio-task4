name = "Trafalgar D Water Law"
age = 21
height = 1.76 
weight = 77

human = [name,age,height,weight]

for i in human :
    print(i," : ",type(i)) 

bmi = weight/height**2
print("BMI of ",name," is : ",round(bmi,2))