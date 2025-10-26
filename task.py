def check_affortability():
     budget=int(input("Enter your budget :"))
     cost=int(input("Enter the cost :"))
     if cost <=budget:
        remaining=budget-cost 
        print("affordable! you have "+str(remaining)+" left")
     else:
         needed=cost-budget
         print("Too expensive you need"+str("needed")+"more")
check_affortability()
