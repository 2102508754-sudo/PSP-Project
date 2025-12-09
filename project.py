names=list(map(str,input().split()))
prices=list(map(float,input().split()))
stock=list(map(int,input().split()))
exit=True

def viewInv(a,b,c):
    print("Name of the item  |  Price  |  Stock  |  Warning")
    for i in range(len(a)):
        if c[i]<5:
            print(f"{a[i]}            |  ₹{b[i]}   |  {c[i]}   |  LOW STOCK  ")
        else:
            print(f"{a[i]}            |  ₹{b[i]}   |  {c[i]}   |  Stock available")
    print("\n\n\n\n\n")


def find(inputName,names):
    for i in range(len(names)):
        if inputName==names[i]:
            return i
    return -1


def purch(inputName,inputQuant,names,prices,stock):
    index=find(inputName,names)
    if inputQuant<=stock[index]:
        stock[index]=stock[index]-inputQuant
        cost=prices[index]*inputQuant
        print("Total Cost = ₹",cost)
    else:
        print("Error(Insufficient Stock)")
    print("\n\n\n\n\n")


while exit:
    print("View Inventory")
    print("Purchase Item")
    print("Restock Item")
    print("Exit")
    i=input()
    if i=="View Inventory":
        viewInv(names,prices,stock)
    elif i=="Purchase Item":
        inputName=input()
        inputQuant=int(input())
        purch(inputName,inputQuant,names,prices,stock)
    elif i=="Restock Item":
        inputName=input()
        inputQuant=int(input())
        index=find(inputName,names)
        stock[index]= stock[index]+inputQuant
    elif i=="Exit":
        break
    print("\n\n\n\n\n")
