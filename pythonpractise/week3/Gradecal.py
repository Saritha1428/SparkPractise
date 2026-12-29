
### 𝐏𝐫𝐨𝐛𝐥𝐞𝐦 𝟒 — 𝐆𝐫𝐚𝐝𝐞 𝐂𝐚𝐥𝐜𝐮𝐥𝐚𝐭𝐨𝐫
Accept marks and calculate a grade
Use the following rules:
 Marks | Grade 
 90–100 | A 
 75–89 | B 
 50–74 | C 
 0–49 | F 

### code
marks=int(input("enter a mark of student"))
if marks>=0 or marks<=100:
    if marks>=90 and marks<=100:
        print("grade is A")
    elif marks>=75 and marks<=89:
        print("grade is B")
    elif marks>=50 and marks<=74:
        print("grade is C")
    else:
        print("grade is F")
else:
    print("enter valid marks")                

Sample input1: enter a mark of student 49
Output: grade is F

Sample input2: enter a mark of student89
Output: grade is B
