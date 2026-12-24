# screen

Clock page CLK2612241900A, published 2026-12-24 19:00 UTC.

screen is one small Python file that works out the pixels per inch of a display. It needs Python 3 and nothing else.

## Sample calls

The same calls as typed in a terminal:

```console
$ python3 screen.py 1280 720 24
61.2 ppi
$ python3 screen.py 1280 1080 24
69.8 ppi
$ python3 screen.py 1280 1440 24
80.3 ppi
$ python3 screen.py 1280 2000 24
98.9 ppi
$ python3 screen.py 1280 2160 24
104.6 ppi
$ python3 screen.py 1920 720 24
85.4 ppi
$ python3 screen.py 1920 1080 24
91.8 ppi
$ python3 screen.py 1920 1440 24
100.0 ppi
$ python3 screen.py 1920 2000 24
115.5 ppi
$ python3 screen.py 1920 2160 24
120.4 ppi
$ python3 screen.py 2560 720 24
110.8 ppi
$ python3 screen.py 2560 1080 24
115.8 ppi
$ python3 screen.py 2560 1440 24
122.4 ppi
$ python3 screen.py 2560 2000 24
135.4 ppi
$ python3 screen.py 2560 2160 24
139.6 ppi
$ python3 screen.py 3000 720 24
128.5 ppi
$ python3 screen.py 3000 1080 24
132.9 ppi
$ python3 screen.py 3000 1440 24
138.7 ppi
$ python3 screen.py 3000 2000 24
150.2 ppi
$ python3 screen.py 3000 2160 24
154.0 ppi
$ python3 screen.py 3840 720 24
162.8 ppi
$ python3 screen.py 3840 1080 24
166.2 ppi
$ python3 screen.py 3840 1440 24
170.9 ppi
$ python3 screen.py 3840 2000 24
180.4 ppi
$ python3 screen.py 3840 2160 24
183.6 ppi
$ python3 screen.py 5120 720 24
215.4 ppi
$ python3 screen.py 5120 1080 24
218.0 ppi
$ python3 screen.py 5120 1440 24
221.6 ppi
$ python3 screen.py 5120 2000 24
229.0 ppi
$ python3 screen.py 5120 2160 24
231.5 ppi
```

## Import it

```python
>>> from screen import calc
>>> calc(2560, 1440, 24)
'122.4'
```

## Table

Every row below was printed by the script itself, with diagonal_in fixed at 24.

| width_px | height_px | result |
|---|---|---|
| 1280 | 720 | 61.2 ppi |
| 1280 | 1080 | 69.8 ppi |
| 1280 | 1440 | 80.3 ppi |
| 1280 | 2000 | 98.9 ppi |
| 1280 | 2160 | 104.6 ppi |
| 1920 | 720 | 85.4 ppi |
| 1920 | 1080 | 91.8 ppi |
| 1920 | 1440 | 100.0 ppi |
| 1920 | 2000 | 115.5 ppi |
| 1920 | 2160 | 120.4 ppi |
| 2560 | 720 | 110.8 ppi |
| 2560 | 1080 | 115.8 ppi |
| 2560 | 1440 | 122.4 ppi |
| 2560 | 2000 | 135.4 ppi |
| 2560 | 2160 | 139.6 ppi |
| 3000 | 720 | 128.5 ppi |
| 3000 | 1080 | 132.9 ppi |
| 3000 | 1440 | 138.7 ppi |
| 3000 | 2000 | 150.2 ppi |
| 3000 | 2160 | 154.0 ppi |
| 3840 | 720 | 162.8 ppi |
| 3840 | 1080 | 166.2 ppi |
| 3840 | 1440 | 170.9 ppi |
| 3840 | 2000 | 180.4 ppi |
| 3840 | 2160 | 183.6 ppi |
| 5120 | 720 | 215.4 ppi |
| 5120 | 1080 | 218.0 ppi |
| 5120 | 1440 | 221.6 ppi |
| 5120 | 2000 | 229.0 ppi |
| 5120 | 2160 | 231.5 ppi |

## Source

```python
#!/usr/bin/env python3
"""screen: pixels per inch of a display."""
import sys
from math import ceil


def calc(a, b, c):
    """Arguments: width_px, height_px, diagonal_in."""
    return round((a*a+b*b)**0.5/c,1)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: screen.py width_px height_px diagonal_in")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "ppi")
```
## Running

```sh
python3 screen.py 2560 1440 24
```

Output:

```
122.4 ppi
```

The arguments, in order, are width_px, height_px, diagonal_in. All of them are plain numbers.

## Errors

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## Notes

Enter the visible diagonal, not the size of the case. Sharpness also depends on how far away you sit.

