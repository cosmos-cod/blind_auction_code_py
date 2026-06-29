from art import logo
print(logo)

def highest(bidding_records):
    high=0
    winner=" "
    for bidder in bidding_records:
        bid_amount=bidding_records[bidder]
        if bid_amount> high:
            high= bid_amount
            winner= bidder

    print(f"the person {winner} won with the highest bid of {high}")


bid={ }
continue_bidding= True
while continue_bidding:
    name=input("what is your name")
    bid_price=int(input("what is your bid price!"))
    bid[name]= bid_price
    contin=input("do you wanna continue ")
    if contin =="no":
        highest(bid)
    elif contin == "yes":
        print("\n" * 25)






