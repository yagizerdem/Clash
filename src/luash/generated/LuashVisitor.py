# Generated from Luash.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .LuashParser import LuashParser
else:
    from LuashParser import LuashParser

# This class defines a complete generic visitor for a parse tree produced by LuashParser.

class LuashVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by LuashParser#script.
    def visitScript(self, ctx:LuashParser.ScriptContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LuashParser#separator.
    def visitSeparator(self, ctx:LuashParser.SeparatorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LuashParser#commandList.
    def visitCommandList(self, ctx:LuashParser.CommandListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LuashParser#pipeline.
    def visitPipeline(self, ctx:LuashParser.PipelineContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LuashParser#command.
    def visitCommand(self, ctx:LuashParser.CommandContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LuashParser#element.
    def visitElement(self, ctx:LuashParser.ElementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LuashParser#targetRedirection.
    def visitTargetRedirection(self, ctx:LuashParser.TargetRedirectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LuashParser#closeRedirection.
    def visitCloseRedirection(self, ctx:LuashParser.CloseRedirectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LuashParser#word.
    def visitWord(self, ctx:LuashParser.WordContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LuashParser#unquotedPart.
    def visitUnquotedPart(self, ctx:LuashParser.UnquotedPartContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LuashParser#escapePart.
    def visitEscapePart(self, ctx:LuashParser.EscapePartContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LuashParser#singleQuotedPart.
    def visitSingleQuotedPart(self, ctx:LuashParser.SingleQuotedPartContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LuashParser#doubleQuotedPart.
    def visitDoubleQuotedPart(self, ctx:LuashParser.DoubleQuotedPartContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LuashParser#variablePart.
    def visitVariablePart(self, ctx:LuashParser.VariablePartContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by LuashParser#commandSubPart.
    def visitCommandSubPart(self, ctx:LuashParser.CommandSubPartContext):
        return self.visitChildren(ctx)



del LuashParser