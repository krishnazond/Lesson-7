marks=int(input("enetr marks for your 5 subjects"))

markOne=int(input("enter your marks"))
markTwo=int(input("enter your marks"))
markThree=int(input("enter your marks"))
markFour=int(input("enter your marks"))
markFive=int(input("enter your marks"))

tot=markOne+markTwo+markThree+markFour+markFive
avg=tot/5

if avg>91 or avg<100:
    print("Grade A1")

elif avg>81 or avg<91:
    print("Grade A2")

elif avg>61 or avg<71:
    print("Grade B2")

elif avg>51 or avg<61:
    print("Grade C1")

elif avg>41 or avg<51:
    print("Grade C2")

elif avg>33 or avg<41:
    print("Grade D")

elif avg>21 or avg<33:
    print("Grade E1")

elif avg>0 or avg<0:
    print("Grade E2")

else:
    print("invalid input")                             