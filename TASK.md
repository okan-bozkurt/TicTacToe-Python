# Task List: Tic Tac Toe Improvements

## Bugs & Fixes

- [ ] **Fix Entry Point Check in OOP Version**
  - **File:** `Tic Tac Toe OOP.py`
  - **Issue:** The `if __name__ == "__main__":` check has a typo (`_name_` and `_main_`).
  - **Fix:** Change to:
    ```python
    if __name__ == "__main__":
        main()
    ```

- [ ] **Fix Win Logic in Procedural Version**
  - **File:** `Tic Tac Toe.py`
  - **Issue:** The `sum()` function call inside `checkWin` is incorrect. It currently adds three values and checks if the *sum result* equals 3 only for the last argument, or syntax is just wrong.
  - **Fix:**
    ```python
    # Current (Wrong):
    if(sum(xState[win[0]],xState[win[1]],xState[win[2]] == 3)):

    # Correct:
    if((xState[win[0]] + xState[win[1]] + xState[win[2]]) == 3):
    ```

- [ ] **Populate main.py**
  - **File:** `main.py`
  - **Issue:** File is empty.
  - **Fix:** Import and run your preferred version or create a menu to select between OOP and Procedural versions.

## Improvements

- [ ] **Input Handling**
  - Add `try-except` blocks to handle non-integer inputs gracefully preventing the game from crashing.

- [ ] **AI Opponent**
  - Implement a Minimax algorithm to allow single-player mode against the computer.
