from lark import Lark

grammar = """
?start: statement+

statement: NAME "=" expr

?expr: expr "+" term   -> add
     | expr "-" term   -> sub
     | term

?term: term "*" factor -> mul
     | term "/" factor -> div
     | factor

?factor: NUMBER        -> number
       | NAME          -> var
       | "(" expr ")"

%import common.CNAME -> NAME
%import common.NUMBER
%import common.WS
%ignore WS
"""

parser = Lark(grammar, parser="lalr", start="start")

print("")

lines = []
while True:
    line = input()
    if line.strip() == "":
        break
    lines.append(line)

code = "\n".join(lines)

tree = parser.parse(code)

print("\n=== AST ===")
print(tree.pretty())