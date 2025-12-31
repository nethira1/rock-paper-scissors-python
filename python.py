import random

# Try loading voice
voice_on = True
try:
    import pyttsx4
    engine = pyttsx4.init()
    engine.setProperty("rate", 150)
except:
    voice_on = False

def speak(text):
    if voice_on:
        engine.say(text)
        engine.runAndWait()

youdict = {"p": 1, "r": -1, "s": 0}
reversedict = {1: "Paper", -1: "Rock", 0: "Scissor"}

print("🎮 Rock Paper Scissor Game 🎮")
speak("Welcome to Rock Paper Scissor game")

while True:
    computer = random.choice([1, -1, 0])

    youstr = input("\nEnter r for Rock, p for Paper, s for Scissor: ").lower()

    if youstr not in youdict:
        print("Invalid input!")
        speak("Invalid input")
        continue

    you = youdict[youstr]

    print(f"Computer chose {reversedict[computer]}")
    print(f"You chose {reversedict[you]}")
    speak(f"Computer chose {reversedict[computer]}. You chose {reversedict[you]}")

    if computer == you:
        result = "This game is a draw"
    elif (computer == 1 and you == -1) or \
         (computer == -1 and you == 0) or \
         (computer == 0 and you == 1):
        result = "You lost the game"
    else:
        result = "You won the game"

    print(result)
    speak(result)

    again = input("\nPlay again? (y/n): ").lower()
    if again != "y":
        speak("Thanks for playing")
        print("👋 Thanks for playing!")
        break


