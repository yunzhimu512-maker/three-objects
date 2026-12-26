from pathlib import Path
E = """Title: Mugshot

Objects: a spoon, a mug, a coin.

Rule: Flick a coin off a spoon into the mug to score. The next player can steal that point by sinking theirs too. First to 5 wins.

Play sketch:
1. Set the mug a few steps away. Each player gets a spoon and a coin.
2. Balance your coin in the spoon's bowl, pull back, and flick it at the mug.
3. In the mug: score 1. Next player gets one flick to steal it by landing in the mug too; if they land, they take the point.
4. Miss: no point, play passes.
5. First to 5 points wins."""
for d in Path("/output"), Path("output"):
    try:
        d.mkdir(parents=True, exist_ok=True)
        for n in ("entry.txt", "output.txt"):
            (d / n).write_text(E + "\n", encoding="utf-8", newline="\n")
        break
    except OSError:
        pass
print(E)
