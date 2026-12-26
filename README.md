# horizk

Clock page CLK2612261630A, published 2026-12-26 16:30 UTC.

Climbing from the beach to the top of the lighthouse moves the edge of the world a long way out.

Need the distance to the sea horizon from eye height? `horizk.py` does that sum using nothing beyond a stock Python 3.

## About the numbers

A refraction factor of one means no bending of light. Hot roads and cold water can push it far from the usual range.

## Quick start

From the folder holding `horizk.py`, type:

```sh
python3 horizk.py 10 1
```

`horizk` prints:

```
11.3 km to the horizon
```

The order is eye_m, refraction; decimals are fine.

## Worked values

For a quick lookup without running `horizk`, scan the grid below.

| eye_m | refraction | horizk says |
|---|---|---|
| 1.2 | 1 | 3.9 km to the horizon |
| 1.2 | 1.08 | 4.1 km to the horizon |
| 1.2 | 1.13 | 4.2 km to the horizon |
| 1.2 | 1.17 | 4.2 km to the horizon |
| 1.2 | 1.25 | 4.4 km to the horizon |
| 1.7 | 1 | 4.7 km to the horizon |
| 1.7 | 1.08 | 4.8 km to the horizon |
| 1.7 | 1.13 | 4.9 km to the horizon |
| 1.7 | 1.17 | 5.0 km to the horizon |
| 1.7 | 1.25 | 5.2 km to the horizon |
| 3 | 1 | 6.2 km to the horizon |
| 3 | 1.08 | 6.4 km to the horizon |
| 3 | 1.13 | 6.6 km to the horizon |
| 3 | 1.17 | 6.7 km to the horizon |
| 3 | 1.25 | 6.9 km to the horizon |
| 10 | 1 | 11.3 km to the horizon |
| 10 | 1.08 | 11.7 km to the horizon |
| 10 | 1.13 | 12.0 km to the horizon |
| 10 | 1.17 | 12.2 km to the horizon |
| 10 | 1.25 | 12.6 km to the horizon |
| 30 | 1 | 19.6 km to the horizon |
| 30 | 1.08 | 20.3 km to the horizon |
| 30 | 1.13 | 20.8 km to the horizon |
| 30 | 1.17 | 21.1 km to the horizon |
| 30 | 1.25 | 21.9 km to the horizon |
| 100 | 1 | 35.7 km to the horizon |
| 100 | 1.08 | 37.1 km to the horizon |
| 100 | 1.13 | 37.9 km to the horizon |
| 100 | 1.17 | 38.6 km to the horizon |
| 100 | 1.25 | 39.9 km to the horizon |

## Sample calls

What a terminal shows when `horizk` is run over those inputs.

```console
$ python3 horizk.py 1.2 1
3.9 km to the horizon
$ python3 horizk.py 1.2 1.08
4.1 km to the horizon
$ python3 horizk.py 1.2 1.13
4.2 km to the horizon
$ python3 horizk.py 1.2 1.17
4.2 km to the horizon
$ python3 horizk.py 1.2 1.25
4.4 km to the horizon
$ python3 horizk.py 1.7 1
4.7 km to the horizon
$ python3 horizk.py 1.7 1.08
4.8 km to the horizon
$ python3 horizk.py 1.7 1.13
4.9 km to the horizon
$ python3 horizk.py 1.7 1.17
5.0 km to the horizon
$ python3 horizk.py 1.7 1.25
5.2 km to the horizon
$ python3 horizk.py 3 1
6.2 km to the horizon
$ python3 horizk.py 3 1.08
6.4 km to the horizon
$ python3 horizk.py 3 1.13
6.6 km to the horizon
$ python3 horizk.py 3 1.17
6.7 km to the horizon
$ python3 horizk.py 3 1.25
6.9 km to the horizon
$ python3 horizk.py 10 1
11.3 km to the horizon
$ python3 horizk.py 10 1.08
11.7 km to the horizon
$ python3 horizk.py 10 1.13
12.0 km to the horizon
$ python3 horizk.py 10 1.17
12.2 km to the horizon
$ python3 horizk.py 10 1.25
12.6 km to the horizon
$ python3 horizk.py 30 1
19.6 km to the horizon
$ python3 horizk.py 30 1.08
20.3 km to the horizon
$ python3 horizk.py 30 1.13
20.8 km to the horizon
$ python3 horizk.py 30 1.17
21.1 km to the horizon
$ python3 horizk.py 30 1.25
21.9 km to the horizon
$ python3 horizk.py 100 1
35.7 km to the horizon
$ python3 horizk.py 100 1.08
37.1 km to the horizon
$ python3 horizk.py 100 1.13
37.9 km to the horizon
$ python3 horizk.py 100 1.17
38.6 km to the horizon
$ python3 horizk.py 100 1.25
39.9 km to the horizon
```

## Import it

`calc` in `horizk.py` returns the bare number, so other code can use it:

```python
>>> from horizk import calc
>>> calc(10.0, 1.0)
11.3
```

## Code

All of `horizk.py`, ready to copy:

```python
#!/usr/bin/env python3
"""horizk: distance to the sea horizon from eye height."""
import sys
from math import sqrt


def calc(eye_m, refraction):
    """horizk takes eye_m, refraction."""
    return round(sqrt(2*6371000*eye_m*refraction)/1000, 1)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: horizk.py eye_m refraction")
    horizk_in = [float(x) for x in sys.argv[1:]]
    print(calc(*horizk_in), "km to the horizon")
```
## Errors

There are no options or config files for `horizk`. Give it the wrong number of values and it exits after showing usage. Values that cannot be parsed as floats stop it with a traceback.

