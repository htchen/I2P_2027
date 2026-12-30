# Setup

Everything in this course runs with a standard installation of Python. No
extra packages are needed.

## 1. Install Python

You need Python 3.9 or newer. Check what you have by typing this in a
terminal (Terminal on macOS and Linux, PowerShell on Windows):

```sh
python3 --version
```

If the command is not found or the version is older than 3.9, install the
current version from [python.org](https://www.python.org/downloads/). On
Windows the command may be `python` or `py` instead of `python3`; use
whichever prints a version number, and use it wherever these notes write
`python3`.

## 2. Choose an editor

Any editor that saves plain text will do. [Visual Studio
Code](https://code.visualstudio.com/) with its Python extension is a good
choice. Set the editor to indent with four spaces, not tabs.

## 3. Get the course materials

Download this repository from its GitHub page (**Code → Download ZIP**), or
clone it:

```sh
git clone https://github.com/htchen/I2P_2027.git
```

Each `weekNN` folder holds the lecture notes, the example programs, and the
practice problems of one week.

## 4. Four ways to run Python

| What you want | Command |
|---------------|---------|
| Try expressions one at a time | `python3` |
| Run a program | `python3 expressions.py` |
| Run a program, then keep its names to experiment with | `python3 -i expressions.py` |
| Run the examples in the docstrings of a file | `python3 -m doctest temperature.py` |

In the interactive interpreter, `>>>` is the prompt. Type `exit()` to leave.

The `doctest` command prints nothing more than the program's own output when
every example gives the expected result. Add `-v` to list each example:

```sh
python3 -m doctest -v temperature.py
```

## 5. Work on a practice problem

1. Open a terminal in the practice folder of the week, for example
   `week01/practice`.
2. Open a starter file such as `p01_total_seconds.py` in your editor. The
   statement is at the top; the function to write is below it.
3. Replace the line `"*** YOUR CODE HERE ***"` with your code.
4. Run the examples:

   ```sh
   python3 -m doctest p01_total_seconds.py
   ```

   No output means that every example passed.
5. Try inputs that the examples do not cover: zero, the largest allowed
   value, equal values. The online judge tests those as well.

## 6. When something goes wrong

| Symptom | Usual cause |
|---------|-------------|
| `python3: command not found` | Python is not installed, or on Windows the command is `python` or `py` |
| `can't open file ...: No such file or directory` | the terminal is in a different folder; move to the folder that holds the file with `cd` |
| `IndentationError` | a body is not indented, or tabs and spaces are mixed |
| `SyntaxError` | a missing colon, comma, quotation mark, or parenthesis, often on the line *before* the one reported |
| the doctests print nothing | that is success |
