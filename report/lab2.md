# Lab 2 Report: Representing Code (rjLox)

<!--
LAYOUT GUIDE
- Sections marked ---AI--- were drafted by Claude (facts about the code, commands, expected outputs).
- Lines marked TODO are for you to write in your own words.
- Delete this comment block before submitting.
-->

## 1. Overview
This lab continues my rjLox language and defines my expression grammar, makes the abstract syntax tree (AST) classes, and prints them. It connects to lab 1 in that the scanner makes the terminals and tokens that the AST will store.


**Files implemented for this lab**

| File | Role |
|---|---|
| `src/exp_grammar.py` | AST node classes (`Expr`, `Binary`, `Unary`, `Grouping`, `Literal`) and the `ExpVisitor` interface |
| `src/ast_printer.py` | `AstPrinter`, a visitor that prints a tree in Lisp-style prefix form |
| `test/lab2/ast_test*.py` | Hard-coded AST test cases |


## 2. Expression Grammar


```
expression → literal | unary | binary | grouping ;
literal    → NUMBER | STRING | "true" | "false" | "nau" ;
grouping   → "(" expression ")" ;
unary      → ( "-" | "!" ) expression ;
binary     → expression operator expression ;
operator   → "==" | "!=" | "<" | "<=" | ">" | ">=" | "+" | "-" | "*" | "/" ;
```

**Terminals** (produced by the Lab 1 scanner): `NUMBER`, `STRING`, `true`, `false`, `nau`,
and the operator/parenthesis tokens.
**Non-terminals** (become AST classes): `expression`, `literal`, `unary`, `binary`, `grouping`.

| Grammar rule | AST class | Fields |
|---|---|---|
| `binary` | `Binary` | `left: Expr`, `operator: Token`, `right: Expr` |
| `unary` | `Unary` | `operator: Token`, `right: Expr` |
| `grouping` | `Grouping` | `expression: Expr` |
| `literal` | `Literal` | `value` (Python `int`/`float`/`str`/`bool`/`None`) |

Unfortunately, the grammar is ambiguous because there's no cases of precedence yet and this'll be added in lab 3.

## 3. Design Choices Relative to Lox

TODO: For each item, say what Lox does, what rjLox does, and why (Ruby/Java influence).

| Feature | Lox | rjLox | Reason |
|---|---|---|---|
| Null literal | `nil` | `nau` | TODO |
| Bang token name | `BANG` | `EXCL` | TODO |
| Slash token name | `SLASH` | `F_SLASH` | TODO |
| Visitor naming | `visitBinaryExpr` (Java) | `visit_binary` (Python style) | TODO |
| Literal printing | Java `toString` | `nau` / `true` / `false` / quoted strings | TODO |
| Class generation | `GenerateAst.java` | written by hand | TODO (or describe your generator if you did the extra credit) |
| TODO: any Java/Ruby operator you added (e.g. `%`, `**`) | — | TODO | TODO |

Expressions can represent the unique challenge of handling each mechanism for the tree. So we need a class, the expression class, that is the blueprint so these can be printed in the AST class.

## 4. Setup and Reproducing the Tests


Run every command from the repository root:

```bash
# Built-in sanity check (the book's example)
python src/ast_printer.py

# Lab 2 test case file | Testing three different cases
python test/lab2/ast_test3.py
```

The test files add `src/` to `sys.path` themselves, so no install step is needed.

## 5. Test Cases

### Test 1: Arithmetic and unary minus

**Purpose:** TODO

**Equivalent source:** `-(12 + 3.5) * 4 / (10 - 2)`

**Hard-coded AST:**
```python
TODO: paste the tree from test/lab2/ast_test1.py
```

**Expected output:** `(/ (* (- (group (+ 12 3.5))) 4) (group (- 10 2)))`

**Actual output:** TODO: paste the output or add a screenshot

**Result:** TODO: Pass / Fail

### Test 2: Comparison and equality operators

**Purpose:** TODO

**Equivalent source:** `1 < 2 == 3 <= 4 != (5 > 6 == 7 >= 8)`

**Hard-coded AST:**
```python
TODO
```

**Expected output:** `(!= (== (< 1 2) (<= 3 4)) (== (> 5 6) (>= 7 8)))`

**Actual output:** TODO

**Result:** TODO

### Test 3: Logic, `nau`, booleans, and strings

**Purpose:** TODO

**Equivalent source:** `!(nau == false) == (true != "lox")`

**Hard-coded AST:**
```python
TODO
```

**Expected output:** `(== (! (group (== nau false))) (group (!= true "lox")))`

**Actual output:** TODO

**Result:** TODO

## 6. Known Limitations and Failing Tests

TODO: Rewrite these in your own words and remove any you fix before submitting.

- **No parser yet:** trees must be built by hand, and precedence is not enforced by anything.
  That comes in Lab 3.
- **`Assign` / `Variable`** (if still in `exp_grammar.py`): copied ahead from Chapter 8,
  not yet supported by `AstPrinter`.
- **`src/token.py` has the same name as Python's built-in `token` module.** It works because
  the tests put `src/` first on `sys.path`, but editors may resolve the wrong module.
- **Failing tests:** TODO: list any, or write "None".

## 7. References

- Nystrom, *Crafting Interpreters*, Chapter 5: Representing Code.
- moreati/pylox: Python Lox implementation used as a design reference.
- For saving time, I did use Claude to help generate the format for some of this markdown file. This will also help in the other labs.
