### ℙ𝕣𝕠𝕓𝕝𝕖𝕞 𝟚 — 𝕃𝕖𝕒𝕡 𝕐𝕖𝕒𝕣 ℂ𝕙𝕖𝕔𝕜𝕖𝕣
Accept a year and determine whether it is a leap year
Rules:
- A year divisible by 400 is a leap year.
- A year divisible by 100 but not 400 is not a leap year.
- Otherwise, a year divisible by 4 is a leap year.

### Code
  year=int(input("Enter a year:"))
if year%4==0:
    print(year,"is a leap year")
elif year%100==0:
    if year%400==0:
        print(year,"is a leap year")
    else:
        print(year,"is not a leap year")
else:
    print(year,"is not a leap year")


Sample Input1 :Enter a year:2023
 output: 2023 is not a leap year

Sample input2 : Enter a year:1900
Outpu :1900 is a leap year
