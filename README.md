🧠 Python Mini Projects<br>

This repository includes two simple yet instructive Python programs designed to practice logic, input validation, and testing.<br>

1. Cows and Bulls Game (cowBull.py)<br>
A classic guessing game where the computer generates a secret 4-digit number, and the player tries to guess it.<br>

How It Works<br>
The program randomly generates a 4-digit number. Digits may repeat.<br>
The player enters a 4-digit guess.<br>
For each guess:<br>
Cows = digits in the correct position.<br>
Bulls = digits that exist in the number but are in the wrong position.<br>
The game continues until the player gets 4 cows (a correct full match).<br>
<br>
How to Run<br>
python cowBull.py<br>
<br>
Example<br>
Welcome to Cows and Bulls!<br>
Enter your 4-digit guess: 1234<br>
Cows: 1, Bulls: 2<br>
Enter your 4-digit guess: 4321<br>
Cows: 0, Bulls: 4<br>
...
<br>
Highlights<br>
Handles repeated digits correctly using collections.Counter.<br>
Validates user input to ensure only 4-digit numeric guesses.<br>
Simple text-based interface.<br>
<br>
2. First Non-Repeating Character (nonrepitive.py)<br>
This script finds the first character in a string that doesn’t repeat.<br>
<br>
How It Works<br>
The function first_non_repeating_char() scans a string twice:<br>
Once to count each character.<br>
Again, to find the first with a count of one.<br>
The comparison is case-sensitive (e.g., A and a are different).<br>
Returns None if no unique character is found.<br>
<br>
How to Run<br>
python nonrepitive.py<br>
<br>
Example<br>
Enter a string: swiss<br>
The first non-repeating character is: 'w'<br>
<br>
Testing<br>
This script also includes built-in unit tests using Python’s unittest module.<br>
They run automatically after the main program finishes.<br>
python nonrepitive.py<br>
<br>
You’ll see both the program’s output and detailed test results.<br>
<br>
🧩 Requirements<br>
Both scripts only use Python’s standard library — no external packages needed.<br>

💡 About These Projects<br>
These small exercises are great for:<br>
Strengthening logic-building and debugging skills.<br>
Practicing structured Python code with functions and validation.<br>
Getting comfortable with test-driven programming using unittest.<br>
<br><br>
👩‍💻 Author <br>
Developed by Laxmi Chari <br>
MCA student passionate about web development, design, and building creative applications.<br>
