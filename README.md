# BBC News Headlines Scraper

Social Eagle GenAI Architect Course — Week 3, Day 5 Assignment

## Project overview

A simple Python script that fetches the BBC News website and prints the first five unique news headlines in the terminal. The headlines are extracted from the webpage HTML using Requests and BeautifulSoup.

## Features

- Fetches BBC News using a browser-like User-Agent header.
- Checks the HTTP status code before parsing.
- Extracts headlines using the inspected HTML selector: `h2[data-testid="card-headline"]`.
- Removes surrounding whitespace and skips empty or duplicate headlines.
- Prints up to five headlines, numbered from 1 to 5.
- Displays a message when fewer than five headlines are found.

## Technologies used

- Python
- Requests
- BeautifulSoup
- Chrome Developer Tools

## Workflow

1. Inspect the headline HTML element in Chrome Developer Tools.
2. Verify the selector in the browser console.
3. Fetch the BBC News webpage using Requests.
4. Check the HTTP status code.
5. Parse the HTML using BeautifulSoup.
6. Extract and clean the headlines.
7. Print the first five unique headlines in the terminal.

## Project structure

```text
bbc_headlines/
├── headlines.py
├── requirements.txt
└── README.md
```

## Installation

1. Open a terminal in the project folder.
2. Create a virtual environment:

   ```bash
   python -m venv venv312
   ```

3. Activate the virtual environment on Windows.

   Command Prompt:

   ```cmd
   venv312\Scripts\activate
   ```

   PowerShell:

   ```powershell
   .\venv312\Scripts\Activate.ps1
   ```

4. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

## Run the application

```bash
python headlines.py
```

## Sample output format

```text
1. First news headline
2. Second news headline
3. Third news headline
4. Fourth news headline
5. Fifth news headline
```

The actual headlines change as BBC News updates its website. The script uses the first five unique headlines in the order returned by the webpage.

## Key learnings

- Fetching webpages using Requests.
- Inspecting HTML tags and attributes in browser Developer Tools.
- Parsing HTML and extracting text using BeautifulSoup.
- Using Python lists, loops and conditional statements to clean and display data.

## Note

This project is built for learning purposes. It relies on the BBC News HTML structure, which may change over time. An internet connection is required.
