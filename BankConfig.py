class Bank:
    def __init__(self,customer,transaction):
        self.customer=customer
        self.transaction=transaction
        self.accounts=[]    
    def create_account(self, account):
        self.accounts.append(account)
    def get_accounts(self):
        return self.accounts

class Customer:
    def __init__(self,name,id):
        self.name=name
        self.id=id
        self.accounts=[]
    def add_account(self,account):
        self.accounts.append(account)
    def get_accounts(self):
        return self.accounts
class Account:
    def __init__(self,account_number,balance):
        self.account_number=account_number
        self.balance=balance
        self.transactions=[]
    def get_account_details(self):
        return f"Account Number: {self.account_number}, Balance: {self.balance}"
    def add_transaction(self,transaction):
        self.transactions.append(transaction)
    def deposit(self,amount):
        self.balance+= amount
        return self.balance
    def withdraw(self,amount):
        if amount>self.get_balance():
            print("Insufficient balance")
        else:
            self.balance -= amount
            return self.get_balance()
    def get_balance(self):
        return self.balance
    def get_transactions(self):
        return self.transactions
    
class Transaction:
    def __init__(self,transaction_id,amount,transaction_type):
        self.transaction_id=transaction_id
        self.amount=amount
        self.transaction_type=transaction_type
    def get_transaction_details(self):
        return f"Transaction ID: {self.transaction_id}, Amount: {self.amount}, Type: {self.transaction_type}"
    
               