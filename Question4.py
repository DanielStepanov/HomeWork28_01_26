# Input number until there are 3 increasing in the row  1 2 3 for example

num: int = int(input("Enter a number: "))
temp: int = num
i: int = 1

while True:
    num: int = int(input("Enter a number: "))

    if num > temp:
        i += 1

    else:
        i = 1

    if i == 3:
        break

    temp = num