import sys

import python_minifier.ast_compat as ast

from .expression_printer import ExpressionPrinter
from .token_printer import Delimiter


class ModulePrinter(ExpressionPrinter):
    """
    Builds the smallest possible exact representation of an ast
    """

    def __init__(self, indent_char='\t', prefer_single_line=False):
        super(ModulePrinter, self).__init__(prefer_single_line=prefer_single_line)
        self.indent_char = indent_char

    def __call__(self, module):
        """
        Generate the source code for an AST

        :param module: The Module to generate code for
        :type module: ast.Module
        :rtype: str

        """

        assert isinstance(module, ast.Module)

        self.visit_Module(module)
        # On Python 2.7, preserve unicode strings to avoid encoding issues
        code = unicode(self.printer) if sys.version_info[0] < 3 else str(self.printer)
        return code.rstrip('\n' + self.indent_char + ';')

    @property
    def code(self):
        # On Python 2.7, preserve unicode strings to avoid encoding issues
        pass

    # region Simple Statements

    def visit_Exec(self, node):
        pass

    def visit_Expr(self, node):
        pass

    def visit_Assert(self, node):
        pass

    def visit_Assign(self, node):
        pass

    def visit_AugAssign(self, node):
        pass

    def visit_AnnAssign(self, node):
        pass

    def visit_Pass(self, node):
        pass

    def visit_Delete(self, node):
        pass

    def visit_Return(self, node):
        pass

    def visit_Print(self, node):
        pass

    def visit_Yield(self, node):
        pass

    def visit_YieldFrom(self, node):
        pass

    def visit_Raise(self, node):
        pass

    def visit_Break(self, node):
        pass

    def visit_Continue(self, node):
        pass

    def visit_Import(self, node):
        pass

    def visit_ImportFrom(self, node):
        pass

    def visit_alias(self, node):
        pass

    def visit_Global(self, node):
        pass

    def visit_Nonlocal(self, node):
        pass

    # endregion

    # region Compound Statements

    def visit_If(self, node, el=False):
        pass

    def visit_For(self, node, is_async=False):
        pass

    def visit_While(self, node):
        pass

    def visit_Try(self, node, star=False):
        pass

    def visit_TryStar(self, node):
        pass

    def visit_TryFinally(self, node):
        pass

    def visit_TryExcept(self, node):
        pass

    def visit_ExceptHandler(self, node, star=False):
        pass

    def visit_With(self, node, is_async=False):
        pass

    def visit_withitem(self, node):
        pass

    def visit_FunctionDef(self, node, is_async=False):
        pass

    def visit_ClassDef(self, node):
        pass

    # endregion

    # region Pattern Matching

    def pattern(self, pattern_node):
        assert isinstance(pattern_node, (ast.MatchValue, ast.MatchAs, ast.MatchStar, ast.MatchOr, ast.MatchSingleton, ast.MatchClass, ast.MatchSequence, ast.MatchMapping))
        self.visit(pattern_node)

    def visit_Match(self, node):
        pass

    def visit_match_case(self, node):
        pass

    def visit_MatchValue(self, node):
        pass

    def visit_MatchSingleton(self, node):
        pass

    def visit_MatchStar(self, node):
        pass

    def visit_MatchSequence(self, node, omit_brackets=False):
        pass

    def visit_MatchMapping(self, node):
        pass

    def visit_MatchClass(self, node):
        pass

    def visit_MatchAs(self, node):
        pass

    def visit_MatchOr(self, node):
        pass

    # endregion

    # region async and await

    def visit_AsyncFunctionDef(self, node):
        pass

    def visit_AsyncFor(self, node):
        pass

    def visit_AsyncWith(self, node):
        pass

    # endregion

    # region Generic Types
    def visit_TypeAlias(self, node):
        pass

    def visit_TypeVar(self, node):
        pass

    def visit_TypeVarTuple(self, node):
        pass

    def visit_ParamSpec(self, node):
        pass

    # endregion

    def visit_Module(self, node):
        pass

    def _suite(self, node_list):

        pass

    def _suite_body(self, node_list):

        pass
