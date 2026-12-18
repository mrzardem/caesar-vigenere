# String Encryption / Decryption

Presentation: [presentation]([PASTE_LINK_HERE](https://docs.google.com/presentation/d/1M3hwT9xyTb01434qGU6QsM76bd5iKoEZ/edit?usp=sharing\&ouid=112197371489327024974\&rtpof=true\&sd=true))

Video: https://youtube.com/live/9jZqHXU6xU0?feature=share

## Overview

This program encrypts and decrypts text using two ciphers: the Caesar cipher and the Vigenere cipher.
The user can type text in the console or load a task from a file. The result is printed on the screen,
and in file mode it is also saved to an output file.

Only English letters are changed. Big and small letters stay big and small.
Spaces, digits and punctuation are not changed.

## How to run

```
python main.py
```

To run the tests:

```
python run\\\\\\\_tests.py
```

Both commands must be run from the project folder. No extra libraries are needed.

## Design

The project has two files:

* `main.py` - the ciphers, reading/writing files and the menu
* `run\\\\\\\_tests.py` - runs the tests and compares the results with the correct answers

Functions in `main.py`:

* `shift\\\\\\\_letter(ch, shift)` - shifts one letter by `shift` positions in the alphabet. If it is not a letter, it returns it without changes
* `caesar\\\\\\\_encrypt(text, key)` - encrypts text with Caesar, calls `shift\\\\\\\_letter` for every character
* `caesar\\\\\\\_decrypt(text, key)` - decrypts Caesar by shifting back (`-key`)
* `clean\\\\\\\_key(key)` - removes everything except letters from the Vigenere key and makes it uppercase
* `vigenere(text, key, sign)` - the main Vigenere function, `sign = 1` encrypts, `sign = -1` decrypts
* `vigenere\\\\\\\_encrypt(text, key)` - calls `vigenere` with `sign = 1`
* `vigenere\\\\\\\_decrypt(text, key)` - calls `vigenere` with `sign = -1`
* `do\\\\\\\_task(cipher, mode, key, text)` - chooses the right cipher and mode
* `read\\\\\\\_task(path)` - reads the cipher, mode, key and text from a file
* `write\\\\\\\_result(path, text)` - writes the result to a file
* `show\\\\\\\_menu()` - prints the menu
* `text\\\\\\\_mode(mode)` - asks the user for the cipher, text and key, then prints the result
* `file\\\\\\\_mode()` - asks for input and output file names and processes the file
* `main()` - the main loop of the program

Function in `run\\\\\\\_tests.py`:

* `run\\\\\\\_test(n)` - runs test number `n` and checks if the answer is correct

## Algorithms

### Caesar cipher

Every letter is moved forward in the alphabet by the key. If we go past Z, we start again from A.

How it works in code:

1. `ord(ch) - ord('A')` gives the position of the letter (A = 0, B = 1, ... Z = 25)
2. add the key
3. `% 26` makes the alphabet go around in a circle
4. `chr()` turns the number back into a letter

Example with key 3:

```
Hello, World!  ->  Khoor, Zruog!
```

To decrypt, we shift by `-key`. Negative keys and keys bigger than 26 also work because of `% 26`.

### Vigenere cipher

It is like Caesar, but every letter has its own shift. The shifts come from the letters of the key word
(A = 0, B = 1, ... Z = 25). When the key ends, it starts again from the beginning.

Example with key LEMON:

```
Text:   A T T A C K   A T   D A W N
Key:    L E M O N L   E M   O N L E
Result: L X F O P V   E F   R N H R
```

The key index `i` grows only on letters, so spaces and punctuation do not use key letters.
`i % len(key)` makes the key repeat.

### Data structures

* strings - for the text, the key and the result
* list - the lines of the input file (`split("\\\\\\\\n")`)
* tuple - `read\\\\\\\_task` returns 4 values at once

## Input file format

```
caesar           <- cipher: caesar or vigenere
encrypt          <- mode: encrypt or decrypt
3                <- key
Hello, World!    <- text (can be more than one line)
```

## Tests

There are 12 tests. Input files are in `tests/input`, correct answers are in `tests/output`.
`run\\\\\\\_tests.py` runs every input file and compares the result with the answer.

|Test|Cipher|Key|What it checks|
|-|-|-|-|
|01|Caesar|3|normal encryption|
|02|Caesar|3|decryption|
|03|Caesar|1|z goes to a (end of alphabet)|
|04|Caesar|-2|negative key|
|05|Caesar|29|key bigger than 26|
|06|Caesar|5|empty text|
|07|Caesar|abc|wrong key, must show an error|
|08|Vigenere|LEMON|normal encryption|
|09|Vigenere|LEMON|decryption|
|10|Vigenere|key|small letters in key, digits in text|
|11|Vigenere|123|key without letters, must show an error|
|12|Vigenere|B|text with two lines|

## Screenshots

Menu:

!\[menu](screenshots/menu.png)

Tests:

!\[tests](screenshots/tests.png)

## Challenges

* Understanding how `% 26` makes the alphabet go in a circle
* In Vigenere, the key index must not move on spaces, otherwise the result is wrong
* The program should not crash when the key is wrong, so I used `try / except`
* Reading a text with many lines from a file

## Improvements

* Add the Russian alphabet
* Add more ciphers

