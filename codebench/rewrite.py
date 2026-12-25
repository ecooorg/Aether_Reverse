"""Ready-made rewrite rules that improve Python code with the standard library only.

Written from five example functions (see README.md). Each rule takes a module tree and changes it in place.
A change is kept only when the caller's check accepts the new source, so a wrong rule costs nothing.
"""

from __future__ import annotations

import ast
from collections.abc import Callable

SECRET_WORDS = ("KEY", "SECRET", "TOKEN", "PASSWORD")


def _functions(tree: ast.Module) -> list[ast.FunctionDef]:
    return [node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]


def _import(tree: ast.Module, name: str, alias: str | None = None) -> None:
    for node in tree.body:
        if isinstance(node, ast.Import) and any(a.name == name and a.asname == alias for a in node.names):
            return
    tree.body.insert(0, ast.Import(names=[ast.alias(name=name, asname=alias)]))


def _code(text: str) -> list[ast.stmt]:
    return ast.parse(text).body


def hashed_membership(tree: ast.Module) -> None:
    """`x in list` inside a loop becomes a set lookup; a result list gets a set of what it holds."""
    for function in _functions(tree):
        for index, loop in reversed(list(enumerate(function.body))):
            if not isinstance(loop, ast.For):
                continue
            appended = {
                n.func.value.id
                for n in ast.walk(loop)
                if isinstance(n, ast.Call)
                and isinstance(n.func, ast.Attribute)
                and n.func.attr == "append"
                and isinstance(n.func.value, ast.Name)
            }
            args = {a.arg for a in function.args.args}
            made: list[str] = []
            for node in ast.walk(loop):
                if not (isinstance(node, ast.Compare) and isinstance(node.ops[0], ast.In | ast.NotIn)):
                    continue
                held = node.comparators[0]
                if not isinstance(held, ast.Name) or held.id not in args | appended:
                    continue
                if held.id not in made:
                    made.append(held.id)
                node.comparators[0] = ast.Name(f"{held.id}_set", ast.Load())
            if not made:
                continue
            for block in ast.walk(loop):
                body = getattr(block, "body", None)
                if not isinstance(body, list):
                    continue
                for at, statement in reversed(list(enumerate(body))):
                    call = statement.value if isinstance(statement, ast.Expr) else None
                    if (
                        isinstance(call, ast.Call)
                        and isinstance(call.func, ast.Attribute)
                        and call.func.attr == "append"
                        and isinstance(call.func.value, ast.Name)
                        and call.func.value.id in made
                    ):
                        item = ast.unparse(call.args[0])
                        body.insert(at + 1, _code(f"{call.func.value.id}_set.add({item})")[0])
            function.body[index:index] = [_code(f"{name}_set = set({name})")[0] for name in made]


def drop_unused(tree: ast.Module) -> None:
    """Remove imports and constant assignments that nothing reads."""
    read = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
    tree.body = [
        node
        for node in tree.body
        if not (isinstance(node, ast.Import) and all((a.asname or a.name.split(".")[0]) not in read for a in node.names))
    ]
    for function in _functions(tree):
        function.body = [
            node
            for node in function.body
            if not (
                isinstance(node, ast.Assign)
                and isinstance(node.value, ast.Constant)
                and all(isinstance(t, ast.Name) and t.id not in read for t in node.targets)
            )
        ]


class _Booleans(ast.NodeTransformer):
    def visit_Compare(self, node: ast.Compare) -> ast.AST:
        right = node.comparators[0]
        if isinstance(node.ops[0], ast.Eq) and isinstance(right, ast.Constant) and right.value is True:
            return node.left
        return node


def plain_booleans(tree: ast.Module) -> None:
    """`flag == True` becomes `flag`."""
    _Booleans().visit(tree)


def guard_clauses(tree: ast.Module) -> None:
    """`if c: work  else: return x` followed by code becomes an early return."""
    for function in _functions(tree):
        for index, node in enumerate(function.body):
            if isinstance(node, ast.If) and len(node.orelse) == 1 and isinstance(node.orelse[0], ast.Return):
                guard = ast.If(test=ast.UnaryOp(ast.Not(), node.test), body=node.orelse, orelse=[])
                function.body[index : index + 1] = [guard, *node.body]
                break


def secrets_from_environment(tree: ast.Module) -> None:
    """A secret written in the module is read from the environment instead."""
    for node in tree.body:
        if (
            isinstance(node, ast.Assign)
            and isinstance(node.value, ast.Constant)
            and isinstance(node.value.value, str)
            and isinstance(node.targets[0], ast.Name)
            and any(word in node.targets[0].id.upper() for word in SECRET_WORDS)
        ):
            node.value = _code(f"os.environ.get({node.targets[0].id!r})")[0].value
            _import(tree, "os")


def parameterised_sql(tree: ast.Module) -> None:
    """An f-string query passed to execute becomes a query with parameters."""
    for function in _functions(tree):
        strings = {
            n.targets[0].id: n.value
            for n in ast.walk(function)
            if isinstance(n, ast.Assign) and isinstance(n.value, ast.JoinedStr) and isinstance(n.targets[0], ast.Name)
        }
        for node in ast.walk(function):
            if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "execute"):
                continue
            if len(node.args) != 1:
                continue
            query = node.args[0]
            if isinstance(query, ast.Name):
                query = strings.get(query.id, query)
            if not isinstance(query, ast.JoinedStr):
                continue
            text, values = "", []
            for part in query.values:
                if isinstance(part, ast.Constant):
                    text += part.value
                else:
                    text += "?"
                    values.append(part.value)
            node.args = [ast.Constant(text.replace("'?'", "?")), ast.Tuple(values, ast.Load())]
        used = {n.id for n in ast.walk(function) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
        function.body = [
            n
            for n in function.body
            if not (
                isinstance(n, ast.Assign)
                and isinstance(n.targets[0], ast.Name)
                and n.targets[0].id in strings
                and n.targets[0].id not in used
            )
        ]


def command_without_shell(tree: ast.Module) -> None:
    """An f-string command run with shell=True becomes a list of arguments."""
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Call) and node.args and isinstance(node.args[0], ast.JoinedStr)):
            continue
        shell = [k for k in node.keywords if k.arg == "shell" and getattr(k.value, "value", None) is True]
        if not shell:
            continue
        parts: list[ast.expr] = []
        for part in node.args[0].values:
            if isinstance(part, ast.Constant):
                parts += [ast.Constant(word) for word in part.value.split()]
            else:
                parts.append(part.value)
        node.args[0] = ast.List(parts, ast.Load())
        shell[0].value = ast.Constant(False)


def close_files(tree: ast.Module) -> None:
    """`f = open(...)` ... `f.close()` becomes a `with` block."""
    for function in _functions(tree):
        body = function.body
        for start, node in enumerate(body):
            if not (
                isinstance(node, ast.Assign)
                and isinstance(node.value, ast.Call)
                and isinstance(node.value.func, ast.Name)
                and node.value.func.id == "open"
                and isinstance(node.targets[0], ast.Name)
            ):
                continue
            name = node.targets[0].id
            for end in range(start + 1, len(body)):
                if ast.unparse(body[end]) == f"{name}.close()":
                    item = ast.withitem(context_expr=node.value, optional_vars=ast.Name(name, ast.Store()))
                    body[start : end + 1] = [ast.With(items=[item], body=body[start + 1 : end] or [ast.Pass()])]
                    break
            break


def vectorised_distances(tree: ast.Module) -> None:
    """Row-by-row Euclidean distances in two loops become one NumPy expression."""
    for function in _functions(tree):
        source = ast.unparse(function)
        args = [a.arg for a in function.args.args]
        loops = [n for n in ast.walk(function) if isinstance(n, ast.For)]
        if len(args) != 2 or len(loops) != 2 or "math.sqrt" not in source:
            continue
        squared = any(
            isinstance(n, ast.BinOp) and isinstance(n.op, ast.Mult) and ast.dump(n.left) == ast.dump(n.right) for n in ast.walk(function)
        )
        if not squared:
            continue
        a, b = args
        function.body = _code(
            f"return np.linalg.norm(np.asarray({a}, dtype=np.float64) - np.asarray({b}, dtype=np.float64), axis=1).tolist()"
        )
        _import(tree, "numpy", "np")
        drop_unused(tree)


RULES: tuple[Callable[[ast.Module], None], ...] = (
    hashed_membership,
    drop_unused,
    plain_booleans,
    guard_clauses,
    secrets_from_environment,
    parameterised_sql,
    command_without_shell,
    close_files,
    vectorised_distances,
)


def improve(source: str, check: Callable[[str], bool]) -> tuple[str, list[str], list[str]]:
    """Apply the rules one by one. Returns the new source, the rules kept and the rules refused by `check`."""
    kept: list[str] = []
    refused: list[str] = []
    for rule in RULES:
        tree = ast.parse(source)
        before = ast.unparse(tree)
        try:
            rule(tree)
            made = ast.unparse(ast.fix_missing_locations(tree))
        except Exception:  # a rule that cannot handle some code leaves it alone
            continue
        if made == before:
            continue
        if check(made):
            source = made
            kept.append(rule.__name__)
        else:
            refused.append(rule.__name__)
    return source, kept, refused
