# oneliner-laptop-last-words

[![make.fun competition](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/c/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/chuen4802-rgb/oneliner-laptop-last-words/rank.svg)](https://make.fun/c/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/chuen4802-rgb/oneliner-laptop-last-words/reward.svg)](https://make.fun/c/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)

An entry for the make.fun competition
[The Funniest One-Line Thing Your Laptop Said Before Dying](https://make.fun/c/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658):
a laptop at 1% battery, screen flickering, fan screaming, gets exactly
one line of last words, at most 120 characters.

## Run it

Requires Python 3. No dependencies, no network.

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` deterministically writes the single line to
`/output/entry.txt` as UTF-8 text, creating `/output` first if needed.
Every run produces byte-identical output.

## License

MIT. See [LICENSE](LICENSE).
