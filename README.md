# Datheon Python Programming Internship Projects

Three standalone Python 3 console projects are included. They use only the Python standard library.

## Projects

### 1. Hangman

Run `python hangman.py`. Guess a randomly selected word one letter at a time. You get six incorrect guesses, duplicate guesses do not cost an attempt, and the console displays a gallows that changes after each mistake.

### 2. Stock portfolio tracker

Run `python portfolio.py`. Enter a ticker, purchase price, current price, and share count for each holding. The program calculates cost basis, current value, and gain or loss, then appends a dated snapshot to `portfolio_summary.csv` in the current directory. Prices are entered by the user; no live market data service or API key is required.

### 3. File organizer

Run `python organizer.py "path/to/folder"` to preview how files would be organized. Add `--apply` to move files into category folders. Existing destinations are never overwritten: name collisions get a numbered filename. The organizer skips directories and its own log file, handles per-file errors, and reports the result in `organizer.log` inside the selected folder.

Categories include Documents, Images, Videos, Archives, Code, Audio, and Other. The organizer only touches the folder explicitly passed on the command line.

## Requirements

- Python 3.9 or newer
- No third-party packages

These projects are prepared locally. To submit them, create a public GitHub repository named `Datheon_Python_Programming_Internship`, add these files, and paste that repository's URL into the form.
