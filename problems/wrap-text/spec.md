# Text in lines of equal length

Write a function `wrap(text, width)` that breaks a text into lines and returns them as a list of strings. `width` is 1 or more.

1. A word is a longest possible sequence of characters without whitespace. How much whitespace stands between two words does not matter.
2. Lines are filled from the first word to the last. A word goes on the current line if it still fits there with one space before it. Otherwise it
   starts a new line.
3. A word longer than `width` always starts a new line. It is cut after every `width` characters. Every full piece is a line of its own. What is
   left at the end, if anything, starts the next line, and further words can follow it there.
4. Every line except the last one of the text is stretched to exactly `width` characters: the spaces are spread over the gaps between its words. If this cannot be
   done evenly, the gaps on the left get one space more than those on the right. A line with only one word is not stretched.
5. The last line has one space in every gap. No line begins or ends with a space.

A text without words gives `[]`.
