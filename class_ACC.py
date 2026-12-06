class Acc:
    def __init__(self, name, balance):
        self.name = name 
        self.balance = balance 

    def deposit(self, n):
        if n > 0:
            self.balance = self.balance + n
            return self.balance
        else:
           return 'Must deposit more than 0'

    def withdraw(self, n):
        if n > self.balance:
            return 'Can not withdraw more than balance'
        elif n < 0:
            return 'Must be greater than 0'
        else:
            self.balance = self.balance - n
            return self.balance
    def transfer (self, amount, othAccount):
        if amount > 0 and amount <= self.balance:
            self.balance = self.balance - amount
            othAccount.balance = othAccount.balance + amount
            return othAccount.balance
        else:
            return('Invalid')

account_dets = Acc('Katie', 1000000)
oth_account = Acc('Max', 90)
#print(account_dets.deposit(50))
#print(account_dets.withdraw(100))
#print(account_dets.transfer(500, oth_account))

# account = []
# while True:
#     account_number = input('Press exit to leave.')
#     if account_number.lower().strip() == 'exit':
#         break
#     if account_number in account:
#         print('Alrady exists')
#         continue
#     # else:
    # bank_obj = 
def search(acNo, customerList): 
     for i in customerList:
        if i[0] == acNo:
            return True
        
     return False
        
        
customerList=[]
while True:
    accn = input('enter account number or exit')
    if accn.lower().strip() == 'exit':
        break
    if search(accn,customerList):
        print('Customer already exists')
    else:
        name = input('Name:')
        balance = input('Balance:')
        accobj = Acc(name,balance)
        customerList.append([accn, accobj])
        

# 

def report(customerList, acNo = ''):
    acNo = str(acNo)
    if acNo == '':
        for i in customerList:
            print(f" {i[0]}, {i[1].name}, {i[1].balance}\n")

    if acNo:
          for m in customerList:
             
               if m[0] == acNo:
                   print(f" {m[0]}, {m[1].name}, {m[1].balance}\n")
                   break 
               
          

          

print(report(customerList, 7744))