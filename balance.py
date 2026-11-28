from py_compile import main


name = input("Enter customer's name: ")
initialaccount = int(input("Enter initial account balance: "))
balance = int(input("Enter balance amount: "))
deposit = int(input("Enter deposit amount: "))
balance = balance+deposit
withdraw = int (input("Enter withdraw amount: "))
balance = balance-withdraw

def selected_transaction(deposit,withdraw):
    pass

print(f"Enter the updated account balance: {balance}")

if __name__ == "__main__":
    main()

print(f"\n---Updated Account Balance---")
print(f"Enter customer's name: {name}")
print(f"Enter initial account balance: {initialaccount}")
print(f"Enter current balance: {balance}")
print(f"Enter deposit amount: {deposit}")
print(f"Enter withdraw amount: {withdraw}")