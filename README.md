# Pygame Demos

This project will include examples and demonstrations on how to use the pygame library for developing games and graphics with Python.

## Installation

First, install Python 3.13.6. On the lab computers:
1. Navigate to the Public drive (P:) in File Explorer.
2. Right click on `Python-3.13.6-amd64.exe` and select "Run as administrator".
3. Sign in or ask a teacher to sign in as an administrator.
4. Check the box for "Add Python 3.13 to PATH".
5. Press "Install Now" and continue with the default installation.
6. Restart the computer to ensure that all updates to the PATH are made.

Second, open this project in Visual Studio Code.
1. When launching Visual Studio Code" it may ask you to trust a connection to your user drive. Select allow to move on.
2. Download a copy of this project from GitHub by selecting the green "Code" button and then "Download ZIP". Unzip the folder to your Documents folder for easy access.
3. Open the new folder in Visual Studio Code (File > Open Folder).

Third, in Visual Studio Code, install the Python extensions.
1. Click on the button on the left with 3 boxes and 1 rotated box.
2. Search for Python and select the verified one from Microsoft.
3. Press install and wait. You may need to reload Visual Studios to use this.

Fourth, open a Terminal in Visual Studio Code using the ribbon at the top.
1. In the terminal, type the following command and press enter:

```bash
python -m venv .venv
```

2. Close the terminal and open a new one. It should automatically load the virtual environment and you should see `(.venv)` on the left of the terminal line in green.
3. Run the command to install the pygame library:

```bash
pip install pygame
```

4. In the terminal, run the Python test file `basic_test.py`. Use the following command to run the program:

```bash
python basic_test.py
```