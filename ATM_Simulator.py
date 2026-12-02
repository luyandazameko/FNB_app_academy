balance = 500

withdrawal = float(input("Enter the amount to withdraw: "))
if withdrawal <= balance:
    print(f"Withdrawal successful. Your new balance is: ${balance - withdrawal:.2f}")
elif withdrawal <= 0:
    print(f"Invalid amount. You must withdraw more than “R0”")
else:
    print(f"Declined. Insufficient funds")