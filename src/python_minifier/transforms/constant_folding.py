import math
import sys

import python_minifier.ast_compat as ast
from python_minifier.ast_annotation import get_parent

from python_minifier.ast_compare import compare_ast
from python_minifier.expression_printer import ExpressionPrinter
from python_minifier.transforms.suite_transformer import SuiteTransformer
from python_minifier.util import is_constant_node


def is_foldable_constant(node):
    """
    Check if a node is a constant expression that can participate in folding.

    We can asume that children have already been folded, so foldable constants are either:
    - Simple literals (Num, NameConstant)
    - UnaryOp(USub/Invert) on a Num - these don't fold to shorter forms,
      so they remain after child visiting. UAdd and Not would have been
      folded away since they always produce shorter results.
    """
    pass


class FoldConstants(SuiteTransformer):
    """
    Fold Constants if it would reduce the size of the source
    """

    def __init__(self):
        super(FoldConstants, self).__init__()

    def fold(self, node):
        # Evaluate the expression
        pass

    def visit_BinOp(self, node):

        pass

    def visit_UnaryOp(self, node):

        pass


def equal_value_and_type(a, b):
    if type(a) != type(b):
        return False

    if isinstance(a, float) and math.isnan(a) and not math.isnan(b):
        return False

    return a == b


def safe_eval(expression):
    pass


def unparse_expression(node):
    pass
