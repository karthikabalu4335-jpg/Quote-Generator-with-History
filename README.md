# Quote Generator with History

A beginner-friendly Quote Generator built with Python Flask, the DummyJSON Quotes API, SQLite, HTML, CSS, and JavaScript.

## Features
- Fetch a random quote from an external API.
- Display the quote and author.
- Automatically save every successfully fetched quote to SQLite.
- View the 50 most recent saved quotes.
- Keep quote history after refreshing or restarting the app.
- Show a helpful error if the API cannot be reached.

## Requirements
- Python 3.9 or newer
- Internet connection

## Setup on Windows

1. Open this project folder in VS Code.
2. Open Terminal.
3. Create a virtual environment:

   ```powershell
   py -m venv .venv
   ```

4. Activate it:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

5. Install dependencies:

   ```powershell
   py -m pip install -r requirements.txt
   ```

6. Start the application:

   ```powershell
   py app.py
   ```

7. Open this address in your browser:

   http://127.0.0.1:5000

The SQLite database (`quotes.db`) is created automatically when the application starts.

## API used
DummyJSON random quotes endpoint:

https://dummyjson.com/quotes/random

No API key is required. The Flask backend requests the quote and saves it to the local SQLite database.

## Project structure

```text
Quote_Generator_with_History/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```
