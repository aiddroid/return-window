"""Predict the range of paddle centers that can catch a descending point."""
import argparse
from math import isfinite


def window(width, x, y, vx, vy, line, paddle, speed, start):
    """y increases downward. Walls reflect perfectly. Time is in seconds."""
    if not all(map(isfinite, (width, x, y, vx, vy, line, paddle, speed, start))):
        raise ValueError('Inputs must be finite')
    if not (0 < paddle <= width and 0 <= x <= width and y <= line
            and vy > 0 and speed >= 0 and paddle/2 <= start <= width-paddle/2):
        raise ValueError('Check board bounds, paddle and downward velocity')
    t = (line-y)/vy
    phase = (x+vx*t) % (2*width)
    hit = width-abs(phase-width)
    half = paddle/2
    left = max(half, hit-half, start-speed*t)
    right = min(width-half, hit+half, start+speed*t)
    return t, hit, (left, right) if left <= right else None


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key, value in dict(width=300, x=260, y=80, vx=100, vy=200, line=280,
                           paddle=60, speed=80, start=150).items():
        parser.add_argument('--'+key, default=value, type=float)
    try:
        t, hit, limits = window(**vars(parser.parse_args()))
    except ValueError as err:
        parser.error(str(err))
    print(f'Time {t:.3f} s | crossing x={hit:.2f}')
    print('Paddle center range %.2f to %.2f' % limits if limits else 'Out of reach')
