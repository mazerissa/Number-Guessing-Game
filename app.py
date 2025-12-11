from flask import Flask
import random

app = Flask(__name__)

# Generate a random number between 0-9 once
TARGET_NUMBER = random.randint(0, 200)

# GIFs
IMAGES = {
    "index": "https://media4.giphy.com/media/v1.Y2lkPTc5MGI3NjExdnYxY2x5Z3h4NzIybTZveTBmbnU0cXdoMjFmNmYyZ2l6eG96djRjaSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/ne3xrYlWtQFtC/giphy.gif",
    "higher": "https://media2.giphy.com/media/v1.Y2lkPWVjZjA1ZTQ3ZHRvdzdoMzE5bGZtc2h1dmFyajE4cnJ0OGtsaGtwdWljbGxneTFlNyZlcD12MV9naWZzX3NlYXJjaCZjdD1n/LtRidSX6NNG5HD0dnB/200.webp",
    "lower": "https://media1.giphy.com/media/v1.Y2lkPTc5MGI3NjExZXFhYW8yd2toNmhtZTY3ZWdpejdpOWFieWQ1Z2thczBpNmhpMW5qNyZlcD12MV9naWZzX3NlYXJjaCZjdD1n/UMfHH9AAruF2w/giphy.webp",
    "wow": "https://media1.giphy.com/media/v1.Y2lkPTc5MGI3NjExejk0bmt3YmR2b3ozOWlya2loc3E2cTl2aW9nMzdja3pleHJpdThxdCZlcD12MV9naWZzX3NlYXJjaCZjdD1n/T70hpBP1L0N7U0jtkq/giphy.webp"
}

def render_page(message, img_url, color):
    return f"""
    <div style="text-align:center">
        <h1 style="color:{color}">{message}</h1>
        <img src="{img_url}">
    </div>
    """

@app.route('/')
def index():
    return render_page("Guess a number from 0 to 200!", IMAGES["index"], "black")

@app.route('/<int:guess>')
def check_guess(guess):
    if guess < TARGET_NUMBER:
        return render_page(f"{guess} is too low!", IMAGES["higher"], "blue")
    elif guess > TARGET_NUMBER:
        return render_page(f"{guess} is too high!", IMAGES["lower"], "red")
    else:
        return render_page(f"Wow! {guess} is correct!", IMAGES["wow"], "green")

if __name__ == '__main__':
    print(f"Target number is: {TARGET_NUMBER}")  # For testing
    app.run(debug=True)
