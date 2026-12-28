# File name patterns

Write a function `matches(pattern, name)` that returns `True` if the pattern describes the whole name, and `False` otherwise.

| In the pattern | Stands for |
|---|---|
| `?` | exactly one character, but not `/` |
| `*` | any number of characters, also none, but not `/` |
| `**` | any number of any characters, also none |
| `[...]` | exactly one character from the set |
| `[!...]` | exactly one character that is not in the set and is not `/` |
| `\` and a character | exactly this character |
| everything else | itself |

- A set consists of single characters and of ranges such as `a-z`. It is never empty. It never contains `/`, `\`, `[` or `]`. `!` is only used
  right after `[`, as shown, and `-` only for ranges, which always go upwards. No other character is special in a set.
- There are never more than two `*` in a row.
- Upper and lower case are different. A name can contain any character.

The pattern is always valid.
