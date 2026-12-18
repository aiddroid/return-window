Return Window field guide
=========================

Estimate where a descending ball will cross a paddle line. Use this small
Python tool when testing an arcade prototype or drawing a trajectory on paper.

First run
---------

Download the two Python files from the
`project <https://github.com/aiddroid/return-window>`_.
In their directory, run the following commands with Python 3.9 or newer.

.. code-block:: console

   $ python3 rally.py
   Time 1.000 s | crossing x=240.00
   Paddle center range 210.00 to 230.00

   $ python3 rally.py --speed 59
   Time 1.000 s | crossing x=240.00
   Out of reach

Reading the answer
------------------

The ball moves 100 units right from 260 on a board 300 units wide.
A reflection at the wall puts it at 240. A paddle 60 units wide
only needs its center to reach 210. It starts at 150, so the minimum
speed is 60 units per second. Run the second example again with
--speed 60. You should see a single possible center.

Change the experiment
---------------------

* Set --vx -460 to test a left-wall reflection. Expect a crossing at 200.
* Set --vx 1300 to check multiple reflections. Expect 240 again.
* Try --paddle 40 with the default velocity. The near edge moves to 220.
* Run python3 -m unittest -v to check the boundary cases.

Choose any consistent length unit. Time is in seconds. The vertical axis
points down. The starting paddle center must keep both edges on the board.

Transfer to play
----------------

In our `browser brick breaker <https://playblockbreakers.com/?utm_source=readthedocs>`_,
wait until a ball is below the last obstacle. Predict its side of arrival
and count the wall contacts before the return. If your prediction fails,
first check whether the ball struck another brick after your call.

These sample speeds are illustrative. The calculation assumes a point ball,
instant paddle acceleration, constant velocity between wall hits and no
intervening collisions. The tool has no connection to live game state.
