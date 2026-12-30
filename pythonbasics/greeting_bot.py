print("===== GREETING BOT =====")

name = input("What is your name? ")

print(f"Hello, {name}! Welcome!")

while True:
    message = input("Say something (type bye to exit): ")

    if message.lower().strip() == "bye":
        print(f"Goodbye, {name}! Have a great day!")
        break
    else:
        print("Nice! Tell me more.")