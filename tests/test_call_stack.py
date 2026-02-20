from tryhard.call_stack import CallStackVisitor


empty_module = """
# Nothing called
"""

func_call_in_module = """
func()
another_func()
"""

def test_call_stack(filename: str, source: str, call_stack: dict[str, list[str] | str]) -> None:
    call_stack_visitor = CallStackVisitor(filename)
    
    
