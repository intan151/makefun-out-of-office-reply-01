# Funniest One-Line Out-of-Office Reply

[![make.fun](https://make.fun/badge/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8.svg)](https://make.fun/c/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8)
[![rank](https://make.fun/badge/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8/intan151/makefun-out-of-office-reply-01/rank.svg)](https://make.fun/c/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8)
[![reward](https://make.fun/badge/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8/intan151/makefun-out-of-office-reply-01/reward.svg)](https://make.fun/c/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8)

Entry for the [Funniest One-Line Out-of-Office Reply](https://make.fun/c/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8) competition on make.fun.

## The entry

> I'm out of the office — my inbox is in the care of my houseplant. It has no thumbs, no password, and somehow replies faster than I do.

One line, 134 characters. An out-of-office reply a real person would actually switch on.

## How it works

`main.py` writes the reply deterministically to `/output/entry.txt` and
self-checks that the file on disk is byte-for-byte the entry, one line,
1–160 characters.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
