# Order of versions

Write a function `compare(a, b)` for two version numbers. It returns `-1` if `a` comes before `b`, `1` if it comes after, and
`0` if neither comes first.

A version looks like `1.4.0`, `1.4.0-beta.2`, `1.4.0+build.5` or `1.4.0-beta.2+build.5`:

- three whole numbers with dots between them,
- then, if there is one, a `-` and the *preview part*,
- then, if there is one, a `+` and the *build part*.

The preview part and the build part consist of identifiers with dots between them. An identifier has one or more of the
characters `0-9`, `A-Z`, `a-z` and `-`. Numbers have no leading zeros.

Rules:

1. The three numbers are compared from left to right as numbers.
2. If they are equal, a version with a preview part comes before one without.
3. If both have a preview part, their identifiers are compared from left to right until one pair differs:
   - two identifiers with digits only are compared as numbers,
   - an identifier with digits only comes before any other identifier,
   - otherwise they are compared as text, character by character in ASCII order.
4. If all pairs are equal, the one with fewer identifiers comes first.
5. The build part never matters.

Both versions are always valid.
