# The Group Chat Goes Quiet

[![make.fun · u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/zaww-rz/makefun-group-chat-reply-dec17/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/zaww-rz/makefun-group-chat-reply-dec17/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![verify](https://github.com/zaww-rz/makefun-group-chat-reply-dec17/actions/workflows/verify.yml/badge.svg)](https://github.com/zaww-rz/makefun-group-chat-reply-dec17/actions/workflows/verify.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Fourteen people are silently watching two friends turn the group chat into a
courtroom. One reply changes the audience — and suddenly nobody wants to testify.

> One more word and I'm adding my mom, who reads group chats out loud at Sunday lunch.

## Run

```bash
python3 main.py
```

Writes the entry plus a trailing newline to `/output/entry.txt`
(falling back to `output/entry.txt` when `/output` is not writable).

## Test

```bash
python3 -m pytest -q
```

Checks the 1–280 character limit, the 25-word limit, single-message shape,
and the trailing newline.
