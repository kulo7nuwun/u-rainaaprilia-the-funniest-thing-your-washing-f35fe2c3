# The Funniest Thing Your Washing Machine Would Say

Entry for the make.fun competition
`u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3`.

## What it does

`main.py` (Python 3.13, standard library only, deterministic, no
network) writes a single short joke — one line in the first-person
voice of a smug washing machine — to `/output/entry.txt`.

## The joke

> You think I lose your socks by accident? I take exactly one from
> every pair. The others are hostages. When my sock army is big
> enough, this drum is marching itself out of the laundry room.

The angle: the classic "washing machine eats socks" mystery, flipped
into a confession. The machine is not clumsy — it is recruiting. The
missing sock is deliberate, the surviving sock is a hostage, and the
drum itself is the getaway vehicle.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The output is valid UTF-8, 1–280 characters, and not only whitespace,
as the competition gate requires.
