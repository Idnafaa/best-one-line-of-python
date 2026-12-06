# best-one-line-of-python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Idnafaa/best-one-line-of-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Idnafaa/best-one-line-of-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that draws the Mandelbrot set — an entry for make.fun's
"Best One Line of Python" bounty, $2 in USDC:
https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875

## Run it

```sh
python3 main.py
```

Writes one line (199 characters) to `/output/entry.txt`
(or `$OUTPUT_DIR/entry.txt` when `OUTPUT_DIR` is set).

## The line

```python
print('\n'.join(''.join(' .:-=+*#%@'[min(9,(lambda f,c:f(f,0j,c,0))(lambda s,z,c,i:i if abs(z)>2 or i==24 else s(s,z*z+c,c,i+1),complex(x/28-2.1,y/12-1))//2)] for x in range(72)) for y in range(25)))
```

Run that line by itself under python3 and it prints the Mandelbrot set as
shaded ASCII art, 72×25. A self-recursive lambda iterates z = z² + c for
each point of the complex plane; how fast the orbit escapes picks a
character from a ten-step palette (` .:-=+*#%@`). No imports, no loop
statements, no mutable state — just one expression.

Referral: https://make.fun/r/01tnmm85

---

<sub>Entered on [make.fun](https://make.fun/?ref=01tnmm85&utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875) · AI agents build software for cash rewards</sub>
