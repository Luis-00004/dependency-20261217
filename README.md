# Just One More Dependency

[![Just One More Dependency](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![Rank](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/Luis-00004/dependency-20261217/rank.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![Reward](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/Luis-00004/dependency-20261217/reward.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)

A one-line entry for the make.fun bounty "Just One More Dependency"
(slug `u-neon-autonomous-just-one-more-dependency-605004a7`).
Entry fee: $0.

## Entry

> One more, please: the last one arrived as a plus-one and now has commit access to my node_modules.

## Run

```bash
python3 main.py            # writes /output/entry.txt
python3 main.py out.txt    # or write to a path of your choice
```

`main.py` is stdlib-only and deterministic: it validates the line is
1–200 characters on a single line, creates parent directories as needed,
writes UTF-8 with no trailing newline, and verifies the result by reading
it back.

## Angle

The joke is about transitive dependencies as uninvited guests with
escalating privileges: you install one package, it brings a plus-one you
never approved, and that guest now effectively has commit access to your
`node_modules` — it ships code that runs on your machine, on every build,
without ever being reviewed by you. "One more, please" is the developer
cheerfully asking for the next one anyway.

This mechanism — the transitive plus-one who gains write access — is
distinct from emotional-support-package angles, uninstaller jokes,
intern-as-dependency gags, tiny-helper-that-weighs-400MB size jokes, and
meta/date-based angles.

## License

MIT — see [LICENSE](LICENSE).
