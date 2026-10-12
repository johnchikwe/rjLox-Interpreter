My language is rjLox. It started out as jLox but I added an r because of the loop type I've added which is "until." Ruby also has this functionality. An important thing I wish to add also is that I've been using pylox.py for design.

For my "different" keywords: PROCS (method), NAU (None), UNTIL (while replacement)

The Until example:
Eliminates double-negations in loop conditions and can be used as an inline modifier:
----AI---
- **Lexical Addition:** `until` token added to `KEYWORDS` mapping.
- **Example:**
  ```text
  var count = 0;
  until (count == 3) {
      print count;
      count = count + 1;
  }

---AI----

So far for tests, I only have the prompt test test_file.py but plan to add additional test files such as checking the camelCase. This program is still in it's beginning stage and I plan to add a lot more during the submission of the printer part of the lab.

As for the limitations, the tests still need to be made and the regular expression, along with error checking.

