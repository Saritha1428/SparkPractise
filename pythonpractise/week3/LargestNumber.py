### ℙ𝕣𝕠𝕓𝕝𝕖𝕞 𝟙 — 𝕃𝕒𝕣𝕘𝕖𝕤𝕥 𝕠𝕗 𝕋𝕙𝕣𝕖𝕖 ℕ𝕦𝕞𝕓𝕖𝕣𝕤
Accept three numbers and identify the largest
𝑅𝑒𝑞𝑢𝑖𝑟𝑒𝑚𝑒𝑛𝑡𝑠:
- Handle all three possible largest values.
- Handle two equal numbers.
- Handle all three numbers being equal.


#### Code  
  a=int(input("enter a value:"))
b=int(input("enter b value:"))
c=int(input("enter c value:"))
if a>b and a>c :
    if a==b or a==c:
        print("larger number a");
    else:
        print("larger number a");
elif b>a and b>c :
    if b==a or b==c:
        print("larger number b");
    else:
        print("larger number b");
elif c>a and c>b :
    if c==a or c==b:
        print("larger number c");
    else:
        print("larger number c"); 
else:
    print("all numbers are equal")      
   
Sample Input1 :enter a value:67
enter b value:67
enter c value:98
Ouput: larger number c
Sample Input2 : enter a value:80
enter b value:80
enter c value:80
Output: all numbers are equal
