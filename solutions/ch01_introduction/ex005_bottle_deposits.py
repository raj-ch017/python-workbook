"""

Exercise 5: Bottle Deposits

Some places charge a small deposit on drink containers and pay it back when the empties
are returned. Here the deposit depends on the size:

    1 litre or less       $0.10
    more than 1 litre     $0.25

Read how many containers of each size are being returned, and print the refund. Show it
with a dollar sign, two decimal places, and commas between groups of three digits after $1,000.00.

"""

print("Type A: Bottles with volume 1 litre or less")
print("Type B: Bottles with volume more than 1 litre")
print()


bottles_a = int(input("Enter the number of Type A containers: "))
bottles_b = int(input("Enter the number of Type B containers: "))

refund_a = round(bottles_a * 0.10, 2)
print(f"\nRefund for Type A containers: ${refund_a:,.2f}")

refund_b = round(bottles_b * 0.25, 2)
print(f"Refund for Type B containers: ${refund_b:,.2f}")

total_refund = refund_a + refund_b
print(f"Total refund: ${total_refund:,.2f}")
