while True:
    score = input("Enter a game score next to the flashing cursor or type the word “stop” to shut down: ")
    if score.strip().lower() == "stop":
        break
    try:
        score = int(score)
        if score < 100:
            print("Good try, keep playing!")
        else:
            print("Wow! That's a new high score!")
    except ValueError:
        print("Invalid input. Please enter a valid number or 'stop'.")