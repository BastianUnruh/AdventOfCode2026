# AdventOfCode2026

This application opens a Streamlit page, hosted locally on the user's computer.
It solves the first 5 puzzles of this year's AdventOfCode once the user uploads their puzzle input data.
Each puzzle can be solved separately by navigating to that day's page. 


## Expected Input Formats:
All puzzle inputs need to be UTF-8 encoded .txt files.

Day 1: File containing several lines of numbers, such as:
```
104\
209\
3386
```

Day 2: File containing 1 line of characters representing the 6 colors 'roygbv', such as:
```
rgbvvvroggbvbvrogbv
```

Day 3: File with several lines (all of the same length), containing only the characters '#' and '.', such as:
```
.##..
.#...
.##..
```

Day 4: File with several lines, containing the characters 'roygbv?', such as:
```
rroy????
r????
???
rob?
```

Day 5: File with one line that contains several space-separated buttons, such as:
```
[5] [*7] [/2] [4->3] [oct] [bksp]
```

Puzzle Input is not included with this application.

## How to get puzzle input?
1) Go to adventofcode.com
2) Log in
3) Navigate to the puzzle (Day 1-5)
4) Click on "Get your puzzle input"
5) Copy the text on the page that opens 
6) Paste it into your text editor
7) Save it as .txt (UTF-8) to your computer

## How to get the puzzle solution:
1) Run this application (Instructions below)
2) Navigate to your day of choice
3) Click the file uploader and select your input file on your computer
4) Click on "Caclulate Solution"
5) Wait for your solution (should take a few seconds)


## Requirements for this application
Python 3.11 or newer\
Internet access on first start 

## Installation and start
1) Download the ZIP or clone the repository
2) Windows: double-click run.bat\
   Mac/Linux: ./run.sh


If the launcher doesn't work, open a terminal in the project folder and run:

Windows:
```
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m streamlit run app.py
```

Mac/Linux:
```
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m streamlit run app.py
```

The first start takes longer, and Ctrl+C stops the app

## Troubleshooting: 
1) Python not found: Install Python 3 (Version 3.11 or newer) on your computer first. 
2) "Incorrect file for this puzzle": Wrong file selected, or file content incorrectly formatted. Try copying it from adventofcode.com again, and read the format requirements above.
3) Browser not opening: Go to http://localhost:8501

## Project Structure:
.streamlit: contains a configuration file

assets: contains images for streamlit pages

helpers: contains helper functions that do the puzzle calculations. This is what actually solves the puzzle.

pages: contains files that open each streamlit page, handle file opening, and call the function that calculates the puzzle solution based on the input data

tests: contains test files


## Running the Tests
Run
```
pip install -r requirements-dev.txt
```

followed by:

```
python -m pytest
```

## Disclaimer

I am not affiliated with AdventOfCode. You can visit their site at adventofcode.com.

This repository does not contain the puzzle input data, or the puzzle question text.

AI was used to help with syntax (mainly Streamlit), for technical advice on how to turn the project into a running application, as well as the "manual commands" section in this README file.
It was also used to generate all images displayed on the Streamlit page.
It was not used to generate the code for solving the puzzles. \
Models used: Claude Opus 5.5, GPT 6.2 Sol Instant (and previous versions)









## License

This project is licensed under the [MIT License](https://opensource.org/license/mit)



