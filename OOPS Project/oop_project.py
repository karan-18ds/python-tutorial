from bank_accounts import *

Karan = BankAccount(1000, "Karan")
Ruhi = BankAccount(2000, "Ruhi")

Karan.getBalance()
Ruhi.getBalance()

Ruhi.deposit(5000)

Karan.withdraw(10000)
Ruhi.withdraw(1000)

Ruhi.transfer(500,Karan)

Jim = InterestRewardsAcct(1000,"Jim")

Jim.getBalance()

Jim.deposit(100)

Jim.transfer(100,Karan)

Blaze = SavingsAcct(1000, "Blaze")

Blaze.getBalance()

Blaze.deposit(100)

Blaze.transfer(1000, Ruhi)

