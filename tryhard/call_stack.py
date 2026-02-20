import ast
from collections import defaultdict
from typing import Any, Mapping

class CallStackVisitor(ast.NodeVisitor):
    def __init__(self, path: str) -> None:
        
        self.path = path
        self.referenses = defaultdict(list)
        self.referenses[path] = ["__python__"]  # Our scripts will run with python and not imported

    def _find_refs(self, root: ast.AST, name: str) -> None:
        for child in ast.iter_child_nodes(root):
            if isinstance(child, ast.Call):
                self.referenses[child.func.id].append(name)
            if isinstance(child, ast.FunctionDef):
                continue
            self._find_refs(child, name)
                
    def visit_FunctionDef(self, node: ast.FunctionDef) -> Any:
        
        self._find_refs(node, node.name)

        self.generic_visit(node)

    def visit_Module(self, node: ast.Module) -> Any:
        self._find_refs(node, self.path)
        
        self.generic_visit(node)

def _get_call_list(target: str, graph: Mapping[str, list], on_top: bool):
    target_callers = graph[target]

    if on_top:
        call_list = []
    else:
        call_list = [target, ]

        
    for caller in target_callers:
        if target == caller:  # Check for recursion
            return [target, ]
        if caller in graph:
            if on_top:
                call_list.append(_get_call_list(caller, graph, False))
            else:
                call_list.extend((_get_call_list(caller, graph, False)))
    return call_list


def get_call_stack(target: str, refs: Mapping[str, list]):
    return {target: _get_call_list(target, refs, True)}


