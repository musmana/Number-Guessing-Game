import random

# Number Guessing Game

print("=" * 50)
print("        NUMBER GUESSING GAME")
print("=" * 50)
print("🎯 I'm thinking of a number between 1 and 20.")
print("💡 You have 5 attempts to guess it!")
print()

# Generate random number
secret_number = random.randint(1, 20)
attempts = 5
attempt_count = 0

print("Let's begin the game!\n")

# Main game loop
while attempt_count < attempts:
    attempt_count += 1
    attempts_left = attempts - attempt_count
    
    print(f"Attempt {attempt_count} of {attempts}")
    
    try:
        guess = int(input("Enter your guess (1-20): "))
    except ValueError:
        print("❌ Please enter a valid number!")
        attempt_count -= 1  # Don't count invalid attempts
        continue
    
    # Validate guess range
    if guess < 1 or guess > 20:
        print("❌ Please enter a number between 1 and 20!")
        attempt_count -= 1  # Don't count invalid attempts
        continue
    
    # Check the guess
    if guess == secret_number:
        print(f"🎉 CONGRATULATIONS! You guessed it!")
        print(f"💫 The number was indeed {secret_number}!")
        print(f"🏆 You won in {attempt_count} attempts!")
        break
    elif guess < secret_number:
        print(f"📈 Too low! Try a higher number.")
    else:
        print(f"📉 Too high! Try a lower number.")
    
    # Provide hints
    if attempts_left > 0:
        print(f"🔄 {attempts_left} attempt(s) remaining.")
        
        # Additional hints
        difference = abs(secret_number - guess)
        if difference <= 2:
            print("💡 You're very close!")
        elif difference <= 5:
            print("💡 You're getting warm!")
        
        print()  # Empty line for readability

else:
    # This executes if while loop completes without break (all attempts used)
    print("\n" + "=" * 40)
    print("          GAME OVER")
    print("=" * 40)
    print(f"😞 Sorry! You've used all {attempts} attempts.")
    print(f"🔢 The secret number was: {secret_number}")
    print("💪 Better luck next time!")

# Final message
print("\n" + "=" * 50)
print("Thanks for playing the Number Guessing Game!")
print("=" * 50)