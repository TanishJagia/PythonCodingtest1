attempts = 5
secret = 27 
while attempts > 0:
    number = int(input("Enter your guess"))
    attempts = attempts - 1
    if number == secret:
        print("You win!")
        break 
    else:
        difference = abs(secret - number)
        if difference <= 10:
            print("Hot 🔥")
        elif difference <= 20:
            print("Warm 🌡️ ")
        elif difference <= 30:
            print("Cold 🥶")
        else:
            print("ice cold 🧊")
        for i in range(attempts):
            print("❤️", end = " ")
        print("Remaining lives left")
if attempts == 0 and number != secret:
    print("You're out of attempts you lose!")
    