# Secret of the Doctor

![picture](picture.jpg)

## Project Overview

"Secret of the Doctor" is a graphical puzzle game built with Python. Players take on the role of a detective invited to Dr. A's house, aiming to unlock all rooms and investigate the truth behind Dr. A's attack. The game features 20 scenes where players can move freely, searching for clue items such as paper airplanes, phones, diaries, and password boxes to enrich the storyline and ultimately uncover the truth. This project is the visualized version of the game assignment, implementing complete scene interaction, item picking and usage, an inventory system, password verification, automated testing, and journey logging.



## Features

- **Scene Interaction**: Features 20 well-designed scenes; players can move freely between scenes using directional buttons.
- **Inventory System**: Supports item picking, inventory viewing, and item usage (e.g., using keys to unlock doors, using tools to obtain clues).
- **Password Verification**: Provides password input fields in specific scenes (e.g., front door, password box) with exception handling mechanisms.
- **Journey Logging**: Automatically records player actions, including timestamps, scene changes, and item pickups/usage.
- **Automated Testing**: Includes unit tests for core functionalities such as scene transitions, password inputs, and item usage.
- **Exception Handling**: Captures and handles potential exceptions (e.g., image loading, user inputs) with prompts to enhance game stability.





## Environment Requirements

1. **Requirements**

   Ensure Python 3.x is installed on your system.

2. **Dependencies**

   This project is built on Python's standard GUI library and typically requires no additional third-party dependencies. Ensure the `unittest` module is available if you wish to run tests.

3. **Run the Game**

   Navigate to the project directory in your terminal or command prompt and execute the following command to start the game:

   ```
   python GameGUI.py
   ```

4. **Run Tests**

   Execute the following command to run automated tests:

   ```
   python TestGameGUI.py
   ```




##  Project Structure

- #### `GameGUI.py`

  Main game program file. Contains core classes such as `SceneApp` (scene and main window control) and `InventoryWindow` (inventory window control), implementing all visual logic and interactive functionalities.

- #### `TestGameGUI.py`

  Automated testing file. Includes `TestSceneApp` and `TestInventoryWindow` test classes to verify the correctness of core logic like scene transitions, password verification, and item usage.

  ​

