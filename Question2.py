# In this code I will get 2 variables from user 1 higher 2 lower
# User will have to input 2 number "higher" must be larger than "lower"
# Until then while loop won't stop

while True:
    lower: int = int(input("Enter a lower number: "))
    higher: int = int(input("Enter a higher number: "))

    if higher <= lower:
        print("Try again wrong inputs")
        continue
    if higher > lower:
        break

# All the numbers between lower and higher will be printed

for lower in range(lower, higher + 1):
    print(lower, end = "  ")
