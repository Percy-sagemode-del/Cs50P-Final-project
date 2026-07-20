# Console Arcade Center: Multi game CLI Engine
#### Video URL: <https://youtu.be/hL5dxWCGaaY>

## Project overview
The **Console Arcade Center** is an interactive terminal-based game engine wriiten in python. It aggregates three classic gameplay system-**Tic-Tac-Toe**, **Rock Paper Scissors**, and a **Magic-8 ball** fortune teller-under a centralized game execution loop.

This project was built to showcase clean CLI architecture, exception handling, an algorith of a win condition checking, and integration testing. By decoupling core game mechanics from simple I/O streams, the code guarentees both human friendly playing and programmatic testability.

---

## Detailed function Reference

To maintain a modular design, 'project.py' isolates operations into clean, single-responsibility functions:

## Core Architectural & flow control

* 'main()' : Manages the global arcade lifecycle, handles game transitions, and asks the user if they want to play again.
* 'getgame()' : Handles menu selections, capturing non intended integers and string exceptions with a 'try-except' validation block.

### Rock Paper Scissors section

* 'Rock_Paper_Scissors()' : orchestrates the game loop, capturing user input, processes the computer's random choice and determines the outcome.
* 'is_win(Player1, Player2) : Evaluates standard game logic rules to return 'True' if 'Player1' defeats 'Player2'.

### Magic 8-ball section

* 'Magic_Ball_Game()' : Prompts teh user for a text based question and prints a randomized classic fortune response.

### Tic Tac Toe section

* 'Tic_Tac_Toe()' : Coordinates the two player game loop, switchng handles between 'X'/'O', and evaluates the win/loss/tie end conditions.
* 'Define_Board()' : Initializes and return a empty 9-slot coordinate dictionary.
* 'Display_Board(board)' : Formats and returns a text based visualisation of the dictionary with a position guide.
* 'Check_Spot(board, position) ' : Returns 'True' if a requested space is empty, preventing illegal moves.
* 'Update_Board(board, player, position)' : Places the current player's token('X' or 'O') into the targeted coordinate key.
* 'Winner(board,player)' : Evaluates if a player has secured 3-in-a-row using a static tuple matrix covering rows, columns, and diagonals.
* 'Check_Full_Board(board)' : Checks if whether the whole board is full with tokens, signaling a tie match.


## Architecture and component design

This project is deliberately structured to maintain separation of concerns. Instead of monolithic game loops, operations are broken down into functional components.

### 1. Main Game Engine ('project.py')

* **Input Sanitation Layer**: safeguards the software against user errors. It uses structural excetion handling and validation arrays to trap invalid choices, ensuring that only pure, verified integers are inputted and recieved by the software.

* **Game Engines**: Mechanics utilize short-circuit evaluations, matrix mappings, and a dynamic key coordinated dictionary instead of fragile, heavy nested conditionals.


### 2. Automated Test Infrastructure ('test_project.py')

To achieve the best verification, the test module uses 'unittest' paired with advanced mocking capabilities via 'unittest.mock.patch':
* **Subtest Parametrization**: Instead of repitive testing blocks, 'self.subTest()' dynamically generates seperate evaluation bubbles for edge cases.

* **Side-Effect Simulation**: Simulates cascading user input errors to test the resilience of the input validation logic until logic conditions are met.

* **Context Control Patching**: Decorators intercept standard I/O streams and psuedo random pick functions to test code functions deterministically.

---

## Installation and setup

### Prequisites
* Python 3.10 or higher.
* 'pip' (python package manager).

### Dependencies
This project relies on the external 'art' package for formatting the ASCII visual layouts. Install it using the provided requirements architecture or directly using pip:

'''bash
pip install art
