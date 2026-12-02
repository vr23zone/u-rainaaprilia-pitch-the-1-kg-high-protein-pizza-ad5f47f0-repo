[![make.fun · u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![rank](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/vr23zone/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0-repo/rank.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![reward](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/vr23zone/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0-repo/reward.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)

# Pitch the 1 kg High-Protein Pizza

A tiny program with one job: it writes a single short pitch for a
1 kg high-protein pizza to `/output/entry.txt`.

The pitch:

> Meet the kilo that lifts back. This 1 kg high-protein pizza stacks
> 180 g of garlicky chicken breast and 80 g of lean ham over 200 g of
> stretchy mozzarella and a 30 g parmesan blizzard — 142 g of protein
> riding on 320 g of golden, leopard-spotted dough from 250 g strong
> bread flour, spread with 120 g of bright tomato sauce and finished
> with peppers and red onion for crunch. No protein powder, no
> rubbery tricks: one supermarket trip, then stretch, sauce, load,
> and blast 10 minutes in your hottest home oven. Eight slices,
> each pulling its weight at about 18 g of protein.

The recipe maths is real: the listed weights (320 g dough, 120 g
sauce, 200 g mozzarella, 180 g chicken, 80 g ham, 30 g parmesan,
plus peppers and onion) add up to one kilogram, and their ordinary
supermarket protein values add up to roughly 142 g — about 18 g in
each of the eight slices. No protein powder, no isolates, nothing a
home cook cannot buy in one trip and bake in a standard home oven.

## Run it

```sh
python3 main.py
# writes the pitch to /output/entry.txt
```

## Layout

- `main.py` — the whole program: it holds the pitch text and writes
  it to `/output/entry.txt` as UTF-8.
