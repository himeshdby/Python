class BankService:
    def __init__(self):
        self.bank = Bank(customer=None, transaction=None)
        self.account=Account(account_number=0,balance=0)
    def create_account(self, customer, initial_balance):
        account = Account(account_number=len(self.bank.get_accounts())+1, balance=initial_balance)
        self.bank.create_account(account)
        customer.add_account(account)
    def get_customer_accounts(self, customer):
        return customer.get_accounts()
    def deposit(self, account, amount):
        account.deposit(amount)
        return account.get_balance()
    def withdraw(self, account, amount):
        account.withdraw(amount)
        return account.get_balance()
    def get_account_balance(self, account):
        return account.get_balance()
    def create_transaction(self, account, amount, transaction_type):
        transaction = Transaction(transaction_id=len(account.get_transactions())+1, amount=amount, transaction_type=transaction_type)
        account.add_transaction(transaction)
        return transaction

from BankConfig import Bank, Customer, Account, Transaction
# Example usage
Customer1 = Customer(name="John Doe", id=1)


customer = Customer("Alice", 1000)
transaction = Transaction("T001", 100, "deposit")

Bank(customer, transaction)  # Pass both required arguments
account1 = Account(account_number=1, balance=500)

service = BankService()
service.create_account(customer,account1)
transactionService =service.create_transaction(account1, transaction, "deposit")
print(f"Customer: {customer.name}, ID: {customer.id}")
print(f"Transaction: {transaction.transaction_id}, Amount: {transaction.amount}, Type: {transaction.transaction_type}")
print(f"transactionService: {transactionService}")

account = customer.get_accounts()[0]
print(f"Current Account: {account}")
balance = service.get_account_balance(account1)
print(f"Initial balance: {balance}")
withdraw_amount = 200
print(f"Withdrew: {withdraw_amount}")
balance1 = service.withdraw(account1, withdraw_amount)
print(f"Current balance: {balance1}")
deposit_amount = 500
service.deposit(account1, deposit_amount)
print(f"Deposited: {deposit_amount}")
print(f"Withdrew: {withdraw_amount}")
balance2 = service.withdraw(account1, withdraw_amount)
print(f"Current balance: {balance2}")
    
    
