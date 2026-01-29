# The task is to get 10 legal junior soccer players which is, age over 12
# and also age lower than 18, if a player is 18 and over the team might be disqualified
# End goal is to count how many player are there and how many of them are 16 and over

player_count = 0
older_player_count = 0
i: int = 0

while True:

    if i == 10:
        break

    player_age: int = int(input("Enter the age of the player: "))
    i += 1

    if player_age >= 18:
        break

    if player_age < 12:
        continue

    player_count += 1

    if player_age >= 16:
        older_player_count += 1


print("There are ", player_count, "players and ", older_player_count, "players who are over 16")