data = """Date,Desc,Amount
2023-01-01,Salary,5000
2023-01-02,Rent,-1200
2023-01-03,Groceries,-150
2023-01-04,Freelance,300"""


rows = data.split('\n')
n=len(rows)

spent=0
earned=0
max_value=0
max_description=""
for i in range(1,n):
    cells=rows[i].split(",")
    print(cells)
    amount=int(cells[2])
    description=cells[1]
    date=cells[0]
    if amount<0:
        spent += amount
    else:
        earned +=amount
    amount=abs(amount)
    if amount>max_value:
        max_value=amount
        max_description=description
print(f"Spent :{spent}")
print(f"Earned :{earned}")
print(f"The largest transaction is for {description}")