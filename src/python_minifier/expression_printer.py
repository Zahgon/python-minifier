import sys

import python_minifier.ast_compat as ast

from python_minifier.token_printer import Delimiter, TokenPrinter
from python_minifier.util import is_constant_node


class ExpressionPrinter(object):
    """
    Builds the smallest possible exact representation of an ast
    """

    def __init__(self, prefer_single_line=False):

        self.precedences = {
            'Lambda': 2,  # Lambda
            'IfExp': 3,  # IfExp
            'comprehension': 3.5,
            'Or': 4,  # BoolOp
            'And': 5,
            'Not': 6,
            'In': 7, 'NotIn': 7, 'Is': 7, 'IsNot': 7, 'Lt': 7, 'LtE': 7, 'Gt': 7, 'GtE': 7, 'NotEq': 7, 'Eq': 7,  # Compare
            'BitOr': 8,
            'BitXor': 9,
            'BitAnd': 10,
            'LShift': 11, 'RShift': 11,
            'Add': 12, 'Sub': 12,
            'Mult': 13, 'Div': 13, 'FloorDiv': 13, 'Mod': 13, 'MatMult': 13,
            'UAdd': 14, 'USub': 14, 'Invert': 14,
            'Pow': 15,
            'Await': 16,
            'Subscript': 17, 'Call': 17, 'Attribute': 17,
            'Tuple': 18, 'Set': 18, 'List': 18, 'Dict': 18, 'ListComp': 18, 'SetComp': 18, 'DictComp': 18, 'GeneratorExp': 18,  # Container
        }

        self.printer = TokenPrinter(prefer_single_line=prefer_single_line)

    def __call__(self, module):
        """
        Generate the source code for an AST

        :param module: The Module to generate code for
        :type module: ast.Module
        :rtype: str

        """

        self.visit(module)
        return str(self.printer)

    def precedence(self, node):
        """
        The precedence of an expression

        Node will usually be an operator or literal.
        Nodes with no precedence value return 0.

        :param node: The AST node to decide precedence for
        :type node: ast.Node
        :rtype: int

        """
        pass

    def visit(self, node):
        """
        Visit a node

        Call the correct visit_ method based on the node type.
        Prefer to call the correct method directly if you already know
        the node type.

        :param node: The node to visit
        :type node: ast.Node

        """

        method = 'visit_' + node.__class__.__name__
        visitor = getattr(self, method, self.visit_Unknown)
        return visitor(node)

    def visit_Unknown(self, node):
        raise RuntimeError('Unknown node %r' % node)

    # region Literals

    def visit_Constant(self, node):
        pass

    def visit_Num(self, node):
        pass

    def visit_Str(self, node):
        pass

    def visit_Bytes(self, node):
        pass

    def visit_List(self, node):
        pass

    def visit_Tuple(self, node):

        pass

    def visit_Set(self, node):
        pass

    def visit_Dict(self, node):
        pass

    def visit_Ellipsis(self, node):
        pass

    def visit_NameConstant(self, node):
        pass

    # endregion

    # region Variables

    def visit_Name(self, node):
        pass

    def visit_Starred(self, node):
        pass

    # endregion

    # region Expressions

    def visit_UnaryOp(self, node):
        pass

    def visit_UAdd(self, node):
        pass

    def visit_USub(self, node):
        pass

    def visit_Not(self, node):
        pass

    def visit_Invert(self, node):
        pass

    def visit_BinOp(self, node):
        pass

    def visit_Add(self, node):
        pass

    def visit_Sub(self, node):
        pass

    def visit_Mult(self, node):
        pass

    def visit_Div(self, node):
        pass

    def visit_FloorDiv(self, node):
        pass

    def visit_Mod(self, node):
        pass

    def visit_Pow(self, node):
        pass

    def visit_LShift(self, node):
        pass

    def visit_RShift(self, node):
        pass

    def visit_BitOr(self, node):
        pass

    def visit_BitXor(self, node):
        pass

    def visit_BitAnd(self, node):
        pass

    def visit_MatMult(self, node):
        pass

    def visit_BoolOp(self, node):
        pass

    def visit_And(self, node):
        pass

    def visit_Or(self, node):
        pass

    def visit_Compare(self, node):

        pass

    def visit_Eq(self, node):
        pass

    def visit_NotEq(self, node):
        pass

    def visit_Lt(self, node):
        pass

    def visit_LtE(self, node):
        pass

    def visit_Gt(self, node):
        pass

    def visit_GtE(self, node):
        pass

    def visit_Is(self, node):
        pass

    def visit_IsNot(self, node):
        pass

    def visit_In(self, node):
        pass

    def visit_NotIn(self, node):
        pass

    def visit_Call(self, node):

        pass

    def visit_keyword(self, node):
        pass

    def visit_IfExp(self, node):

        pass

    def visit_Attribute(self, node):
        pass

    # endregion

    # region Subscripting

    def visit_Subscript(self, node):

        pass

    def visit_Index(self, node):
        pass

    def visit_Slice(self, node):
        pass

    def visit_ExtSlice(self, node):

        pass

    # endregion

    # region Comprehensions

    def visit_ListComp(self, node):
        pass

    def visit_SetComp(self, node):
        pass

    def visit_GeneratorExp(self, node, omit_parens=False):

        pass

    def visit_DictComp(self, node):
        pass

    def visit_comprehension(self, node):
        pass

    # endregion

    # region Function and Class definitions

    def visit_Lambda(self, node):

        pass

    def visit_arguments(self, node):
        pass

    def visit_arg(self, node):
        pass

    def visit_Repr(self, node):
        pass

    # endregion

    def visit_Expression(self, node):
        pass

    def _expression(self, expression):
        pass

    def _testlist(self, test):
        pass

    def _exprlist(self, exprlist):
        pass

    def _yield_expr(self, yield_node):
        pass

    @staticmethod
    def _is_right_associative(operator):
        pass

    @staticmethod
    def _is_left_associative(operator):
        pass

    def _lhs(self, left_node, op_node):
        pass

    def _rhs(self, right_node, op_node):
        pass

    def visit_JoinedStr(self, node):
        pass

    def visit_TemplateStr(self, node):
        pass

    def visit_NamedExpr(self, node):
        pass

    def visit_Await(self, node):
        pass
