# Number Guessing Game (Flask)

A fun Flask web app where you guess a number between 0 and 200. Enter your guess in the URL and get instant feedback—too high, too low, or correct—paired with colorful messages and entertaining GIFs. Simple, interactive, and perfect for practicing basic Python and Flask skills.

## Features
- Random target number between 0 and 200.
- Feedback with hints and GIFs.
- Color-coded messages for high, low, and correct guesses.
- Single-file Flask app.

## Setup & Installation
1. Ensure Python 3.7+ is installed.
2. Install Flask:
```bash
pip install Flask
```
3. Save the Python code as `app.py`.

## Running the App

1. Start the server:

```bash
python app.py
```

2. Open your browser:

```
http://127.0.0.1:5000/
```

3. Make a guess by adding a number to the URL:

```
http://127.0.0.1:5000/123
```

## How It Works

* The target number is randomly generated when the server starts.
* Routes:

  * `/` : Welcome page.
  * `/<int:guess>` : Checks the guess.
* Feedback:

  * Too low → blue text + GIF
  * Too high → red text + GIF
  * Correct → green text + GIF

## Notes

* Target number is printed to the console for testing.
* GIFs are hosted externally via Giphy.

```

You can save this directly as `README.md` in your project folder.
```
