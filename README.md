# The Senior Loop

**Coding, System Design, Debugging and Behavioral Interviews at Top Tech Companies in the AI Era**

By Rik Kisnah

This is the companion site for the book. It holds the full code and the worksheets. The book itself is on Amazon: [Kindle eBook](https://www.amazon.com/dp/B0HTK9ML6F) and [paperback](https://www.amazon.com/dp/B0HW3X9PJ8).

<img src="cover.jpg" alt="Cover of The Senior Loop" width="240">

## What is here

| Folder | Contents |
|---|---|
| `code/` | Every listing in the book as a complete, runnable Python file, with tests, one folder per chapter |
| `worksheets/` | The story bank worksheet, the Python and Linux cheat sheets and the eight-week plan, as files to copy and fill in |

## Contents of the book

**Part I: The interview in the AI era**

1. What changed and what did not
2. What a senior loop measures
3. Anatomy of a loop
4. Preparing with AI

**Part II: Behavioral**

5. The story shape and the story bank
6. The questions you will be asked
7. Company flavors
8. Questions about you and about AI

**Part III: Coding**

9. How a coding round is scored
10. The patterns
11. The practical coding round
12. Coding with an AI assistant in the room
13. Python under the clock

**Part IV: System design**

14. The design method
15. Building blocks and numbers
16. Worked design: a token usage and limits service
17. Worked design: an inference API
18. Worked design: a training job scheduler
19. The design review round and the senior signals

**Part V: Debugging**

20. How to run a troubleshooting question
21. Linux cases
22. Debugging code you did not write
23. Distributed and GPU fleet debugging

**Part VI: AI roles and the close**

24. Interviewing for AI roles
25. The week before, the day, and after

## Running the code

Python 3 and the standard library. There is nothing to install.

```sh
git clone https://github.com/rikkisnah/the-senior-loop.git
cd the-senior-loop
sh code/run_all_tests.sh                               # every chapter
python3 -m unittest discover -s code/ch10_patterns -v  # one chapter
```

Folders named `starter` or `buggy` hold code as a candidate first receives it. Their tests fail on purpose, and the script skips them.

## Copyright

Text copyright © 2026 Rik Kisnah. All rights reserved. The code is provided for learning, without warranty of any kind.
