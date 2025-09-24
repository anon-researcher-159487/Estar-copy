import ast
import os
import argparse
import json

def find_py_files(root):
    for dirpath, dirs, files in os.walk(root):
        for f in files:
            if f.endswith(".py"):
                yield os.path.join(dirpath, f)

def module_name_from_path(root, path):
    rel = os.path.relpath(path, root)
    return rel.replace(os.sep, ".").rsplit(".py", 1)[0]

class FuncVisitor(ast.NodeVisitor):
    def __init__(self, module):
        self.module = module
        self.current = None
        self.defs = {}  # fullname -> (module, lineno, kind)
        self.calls = []  # (caller_fullname, callee_name, lineno)
    def visit_FunctionDef(self, node):
        fullname = f"{self.module}.{node.name}"
        self.defs[fullname] = {"module": self.module, "lineno": node.lineno, "kind": "function"}
        prev = self.current
        self.current = fullname
        self.generic_visit(node)
        self.current = prev
    def visit_AsyncFunctionDef(self, node):
        self.visit_FunctionDef(node)
    def visit_ClassDef(self, node):
        cls = f"{self.module}.{node.name}"
        # record methods inside class
        for n in node.body:
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                method_full = f"{cls}.{n.name}"
                self.defs[method_full] = {"module": self.module, "lineno": n.lineno, "kind": "method"}
        prev = self.current
        # visit class body to capture calls inside methods
        self.current = None
        self.generic_visit(node)
        self.current = prev
    def visit_Call(self, node):
        if self.current is None:
            caller = f"{self.module}.<top>"
        else:
            caller = self.current
        # try to extract a callable name
        name = None
        func = node.func
        if isinstance(func, ast.Name):
            name = func.id
        elif isinstance(func, ast.Attribute):
            # get full attr chain like a.b.c
            parts = []
            cur = func
            while isinstance(cur, ast.Attribute):
                parts.append(cur.attr)
                cur = cur.value
            if isinstance(cur, ast.Name):
                parts.append(cur.id)
            parts.reverse()
            name = ".".join(parts)
        if name:
            self.calls.append((caller, name, node.lineno))
        self.generic_visit(node)

def build_index(root):
    # parse modules, collect defs and calls
    all_defs = {}  # simple name -> set of fullnames
    visitors = {}
    for path in find_py_files(root):
        module = module_name_from_path(root, path)
        try:
            src = open(path, "r", encoding="utf-8").read()
            tree = ast.parse(src, path)
        except Exception as e:
            print(f"Skipping {path}: parse error {e}")
            continue
        v = FuncVisitor(module)
        v.visit(tree)
        visitors[module] = v
        for fullname in v.defs:
            short = fullname.split(".")[-1]
            all_defs.setdefault(short, set()).add(fullname)
    return visitors, all_defs

def resolve_calls(visitors, all_defs):
    edges = set()
    nodes = set()
    for module, v in visitors.items():
        for caller, callee_name, lineno in v.calls:
            # try exact fullname resolution: module.callee_name, or class.method patterns
            possible = set()
            # 1) callee_name as short name
            if callee_name in all_defs:
                possible |= all_defs[callee_name]
            # 2) dotted name: try to match any fullname ending with callee_name
            # (this catches module.func and Class.method like mod.Class.method)
            for short, fullnames in all_defs.items():
                pass
            # heuristics: if callee_name contains dots, match suffixes
            for candidate_list in all_defs.values():
                for fn in candidate_list:
                    if fn.endswith(callee_name):
                        possible.add(fn)
            if not possible:
                # record unknown callee as node
                callee_node = f"?::{callee_name}"
                nodes.add(callee_node)
                nodes.add(caller)
                edges.add((caller, callee_node))
            else:
                for target in possible:
                    nodes.add(caller)
                    nodes.add(target)
                    edges.add((caller, target))
    return nodes, edges

def write_dot(nodes, edges, out_path):
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("digraph callgraph {\n")
        f.write("  rankdir=LR;\n")
        for n in sorted(nodes):
            # sanitize label
            label = n.replace('"', '\\"')
            shape = "box" if n.startswith("?::") else "ellipse"
            f.write(f'  "{n}" [label="{label}" shape={shape}];\n')
        for a,b in sorted(edges):
            f.write(f'  "{a}" -> "{b}";\n')
        f.write("}\n")
    print(f"Wrote DOT to {out_path}")

def write_json(nodes, edges, out_path):
    data = {"nodes": sorted(nodes), "edges": [{"from": a, "to": b} for a,b in sorted(edges)]}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    print(f"Wrote JSON to {out_path}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="estar", help="package root to scan")
    ap.add_argument("--dot", default="call_graph.dot", help="output DOT file")
    ap.add_argument("--json", default="call_graph.json", help="output JSON file")
    args = ap.parse_args()
    visitors, all_defs = build_index(args.root)
    nodes, edges = resolve_calls(visitors, all_defs)
    write_dot(nodes, edges, args.dot)
    write_json(nodes, edges, args.json)

if __name__ == "__main__":
    main()