# Return Window

A Python calculator for a familiar arcade decision. A ball is coming down the right side, a bonus is falling on the left, and you have a second to move. How far can the center of your paddle move and still catch the ball?

Run with Python 3.9 or later. No dependencies or game files are needed.

    python3 rally.py
    python3 rally.py --speed 59
    python3 -m unittest -v

## One bounce, two constraints

On a 300-unit board the ball starts at x = 260. It moves 100 units right in the second before it reaches the paddle line. It uses 40 to get to the wall and spends the remaining 60 moving left. It crosses at 240.

A 60-unit paddle can catch that shot with its center anywhere from 210 to 270. Starting at 150 and moving at most 80 units in that second, it can only get as far right as 230. The overlap is **210 through 230**. Slow the paddle to 59 and even the near edge is out of reach.

## Use the model

Pass board width, position, signed horizontal speed, downward speed, crossing height, full paddle width, maximum paddle speed and initial center as named arguments. Run python3 rally.py --help for the flags. Use a single length unit and seconds throughout.

    from rally import window
    seconds, crossing, centers = window(300, 260, 80, -460, 200, 280, 60, 80, 150)
    assert centers == (170, 230)

The model uses a point ball, perfect side reflections and immediate paddle motion. It counts an exact edge touch. It assumes no brick hits or speed changes before the next crossing. All numbers here are teaching examples.

For a visual exercise, try our [Play Block Breakers browser game](https://playblockbreakers.com/?utm_source=github). Wait for a clear descent, call the landing side, then watch how much room you have to move. The calculator runs independently and does not read the game.
