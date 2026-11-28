# The Moon Finally Answers Back

[![Competition](https://make.fun/badge/u-mang-the-moon-finally-answers-back-781a7ec1.svg)](https://make.fun/)
[![Rank](https://make.fun/badge/u-mang-the-moon-finally-answers-back-781a7ec1/Kendisamar01/u-mang-moon/rank.svg)](https://make.fun/)
[![Reward](https://make.fun/badge/u-mang-the-moon-finally-answers-back-781a7ec1/Kendisamar01/u-mang-moon/reward.svg)](https://make.fun/)

One line, spoken by the Moon, answering the wishes, howls and late-night promises aimed at it. The program is pure Python standard library: it validates the line and writes its UTF-8 bytes to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write somewhere else for a local test.

## The line

> I've heard every wish, every howl, every 2 a.m. promise to sleep early. The eclipse was me looking away.

## Eight drafts considered

1. You named a software bug after me for sixty years and now you want my light for free. Fine. The tides are a subscription now.
2. Yes, I saw you howling. No, I'm not impressed. The wolves at least bring snacks.
3. I watched you wish for money, love, and abs. You got a gym trial email. You're welcome.
4. Every month you promise to sleep early. Every month I watch you fail at 2 a.m. The eclipse was me looking away.
5. Romance: you stare at me nightly from a distance and send your complaints in the form of dogs.
6. I've heard every wish, every howl, every 2 a.m. promise to sleep early. The eclipse was me looking away.
7. You wish on me, howl at me, and at 2 a.m. promise to sleep early. The eclipse was me looking away.
8. I'm the Moon. You wish on me, howl at me, then break your sleep promise by 2 a.m. The eclipse was me looking away.

Draft 6 was tightened into the final line: it answers all three kinds of messages, keeps the tired old voice, and saves its turn for the eclipse.

## Run

```sh
python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/moon-entry python3 main.py
```

## License

MIT
