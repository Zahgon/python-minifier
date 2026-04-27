import python_minifier.ast_compat as ast
from python_minifier.ast_annotation import get_parent, add_parent as add_node_parent

from python_minifier.rename.mapper import add_parent


class NodeVisitor(object):
    def visit(self, node):
        """Visit a node."""
        method = 'visit_' + node.__class__.__name__
        visitor = getattr(self, method, self.generic_visit)
        return visitor(node)

    def generic_visit(self, node):
        """Called if no explicit visitor function exists for a node."""
        pass

    def visit_Constant(self, node):
        pass


class SuiteTransformer(NodeVisitor):
    """
    Transform suites of instructions
    """

    def __call__(self, node):
        return self.visit(node)

    def visit_ClassDef(self, node):
        pass

    def visit_FunctionDef(self, node):
        pass

    def visit_AsyncFunctionDef(self, node):
        pass

    def visit_For(self, node):
        pass

    def visit_AsyncFor(self, node):
        pass

    def visit_If(self, node):
        pass

    def visit_Try(self, node):
        pass

    def visit_While(self, node):
        pass

    def visit_With(self, node):

        pass

    def visit_AsyncWith(self, node):
        pass

    def visit_Module(self, node):
        pass

    def suite(self, node_list, parent):
        return [self.visit(node) for node in node_list]

    def generic_visit(self, node):
        pass

    def add_child(self, child, parent, namespace=None):
        def nearest_function_namespace(node):
            """
            Return the namespace node for the nearest function scope.

            This could be itself.

            :param node: The node to get the function namespace of
            :type node: ast.Node
            :rtype: ast.Node

            """

            if isinstance(node, (ast.FunctionDef, ast.Module, ast.AsyncFunctionDef)):
                return node
            return nearest_function_namespace(get_parent(node))

        if namespace is None:
            namespace = nearest_function_namespace(parent)

        add_node_parent(child, parent=parent)
        add_parent(child, namespace=namespace)
        return child
