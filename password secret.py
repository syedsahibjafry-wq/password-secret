secret_word = "python123"
user_guess = input("Enter the secret password. ")
if user_guess == secret_word:
    print("You have gotten the word correct. Welcome to the database.")
else:
    print("Wrong password. Get Out.")
