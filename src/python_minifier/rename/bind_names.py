import python_minifier.ast_compat as ast

from python_minifier.rename.binding import NameBinding
from python_minifier.rename.util import arg_rename_in_place, builtins, get_global_namespace
from python_minifier.transforms.suite_transformer import NodeVisitor


class NameBinder(NodeVisitor):
    """
    Create a NameBinding for each name that is bound

    The NameBinding is added to the bindings dictionary in the namespace node the name is local to.
    """

    def __call__(self, module):
        assert isinstance(module, ast.Module)
        module.tainted = False
        module.preserved = set()
        return self.visit(module)

    def get_binding(self, name, namespace):
        if name in namespace.global_names and not isinstance(namespace, ast.Module):
            return self.get_binding(name, get_global_namespace(namespace))

        # nonlocal names should not create a binding in any context
        assert name not in namespace.nonlocal_names

        for binding in namespace.bindings:
            if binding.name == name:
                break
        else:  # weeee!
            binding = NameBinding(name)
            namespace.bindings.append(binding)

            if name in dir(builtins):
                binding.disallow_rename()

        if name in namespace.nonlocal_names and isinstance(namespace, ast.Module):
            # This is actually a syntax error - but we want the same syntax error after minifying!
            binding.disallow_rename()

        if isinstance(namespace, ast.ClassDef):
            # This name will become an attribute of the class, so it can't be renamed
            binding.disallow_rename()

        return binding

    def visit_Name(self, node):
        pass

    def visit_ClassDef(self, node):
        pass

    def visit_FunctionDef(self, node):
        pass

    def visit_AsyncFunctionDef(self, node):
        pass

    def visit_alias(self, node):
        pass

    def visit_arguments(self, node):
        # varargs, kwarg can't be nonlocal
        pass

    def visit_arg(self, node):
        # Args can't be nonlocal
        pass

    def visit_ExceptHandler(self, node):
        pass

    def visit_Global(self, node):
        pass

    def visit_MatchAs(self, node):
        pass

    def visit_MatchStar(self, node):
        pass

    def visit_MatchMapping(self, node):
        pass

    def visit_TypeVar(self, node):
        pass

    def visit_TypeVarTuple(self, node):
        pass

    def visit_ParamSpec(self, node):
        pass


def bind_names(module):
    """
    Bind names to their local namespace

    :param module: The module to bind names in
    :type: :class:`ast.Module`

    """

    NameBinder()(module)
