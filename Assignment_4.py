stock = {"python": 5, "algebra": 3, "physics": 4, "history": 2}
def read_amount(text):
    text=text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    copies=int(text)
    if copies<1 or copies>10:
        raise ValueError("amount must be from 1 to 10")
    return copies

def sell(stock,title,amount):
    selled_copies=stock[title]
    if amount > selled_copies:
        raise ValueError(f"only {selled_copies} left")
    stock[title]=selled_copies-amount

def handle_line(stock,line):
    if line.count(":") != 1:
        raise ValueError("use the format 'title: amount'")
    name,amount_of_name=line.split(":")
    names=name.strip().lower()
    amount=read_amount(amount_of_name)
    sell(stock,names,amount)
    return names,amount

stock = {"python": 5, "algebra": 3, "physics": 4, "history": 2}
sold={}
accepted=0
rejected=0
results=[]
while True:
    sale=input("Enter a sale: ")
    if sale.strip().lower()=="done":
        break
    try:
        title,amount=handle_line(stock,sale)
    except ValueError as error:
        rejected=rejected+1
        results.append(f"{sale}->{error}")
    except KeyError as error:
        rejected=rejected+1
        results.append(f"{sale}->unknown book{error}")
    else:
        sold[title]=sold.get(title,0)+amount
        accepted=accepted+1
        results.append(f"{sale}->sold")


for line in results:
    print(line)
print(f" Accepted: {accepted}")
print(f" Rejected: {rejected}")
if not sold:
    print(f"Sold:none")
else:
    print("Sold:")
    for title,copies in sold.items():
        print(f"{title}:{copies}")
    best_seller=None
    for title,copies in sold.items():
        if best_seller is None or copies>sold[best_seller]:
            best_seller=title
    print(f"Best seller:{best_seller}")
out_list=[]

for title,gone in stock.items():
    if gone ==0:
        out_list.append(title)
if len(out_list)==0:
    print("Out of stock: none")
else:
    print(f"Out of stock:{','.join(out_list)}")
  
