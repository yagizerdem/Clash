# Generated from Luash.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .LuashParser import LuashParser
else:
    from LuashParser import LuashParser

# This class defines a complete listener for a parse tree produced by LuashParser.
class LuashListener(ParseTreeListener):

    # Enter a parse tree produced by LuashParser#script.
    def enterScript(self, ctx:LuashParser.ScriptContext):
        pass

    # Exit a parse tree produced by LuashParser#script.
    def exitScript(self, ctx:LuashParser.ScriptContext):
        pass


    # Enter a parse tree produced by LuashParser#separator.
    def enterSeparator(self, ctx:LuashParser.SeparatorContext):
        pass

    # Exit a parse tree produced by LuashParser#separator.
    def exitSeparator(self, ctx:LuashParser.SeparatorContext):
        pass


    # Enter a parse tree produced by LuashParser#commandList.
    def enterCommandList(self, ctx:LuashParser.CommandListContext):
        pass

    # Exit a parse tree produced by LuashParser#commandList.
    def exitCommandList(self, ctx:LuashParser.CommandListContext):
        pass


    # Enter a parse tree produced by LuashParser#pipeline.
    def enterPipeline(self, ctx:LuashParser.PipelineContext):
        pass

    # Exit a parse tree produced by LuashParser#pipeline.
    def exitPipeline(self, ctx:LuashParser.PipelineContext):
        pass


    # Enter a parse tree produced by LuashParser#command.
    def enterCommand(self, ctx:LuashParser.CommandContext):
        pass

    # Exit a parse tree produced by LuashParser#command.
    def exitCommand(self, ctx:LuashParser.CommandContext):
        pass


    # Enter a parse tree produced by LuashParser#element.
    def enterElement(self, ctx:LuashParser.ElementContext):
        pass

    # Exit a parse tree produced by LuashParser#element.
    def exitElement(self, ctx:LuashParser.ElementContext):
        pass


    # Enter a parse tree produced by LuashParser#targetRedirection.
    def enterTargetRedirection(self, ctx:LuashParser.TargetRedirectionContext):
        pass

    # Exit a parse tree produced by LuashParser#targetRedirection.
    def exitTargetRedirection(self, ctx:LuashParser.TargetRedirectionContext):
        pass


    # Enter a parse tree produced by LuashParser#closeRedirection.
    def enterCloseRedirection(self, ctx:LuashParser.CloseRedirectionContext):
        pass

    # Exit a parse tree produced by LuashParser#closeRedirection.
    def exitCloseRedirection(self, ctx:LuashParser.CloseRedirectionContext):
        pass


    # Enter a parse tree produced by LuashParser#word.
    def enterWord(self, ctx:LuashParser.WordContext):
        pass

    # Exit a parse tree produced by LuashParser#word.
    def exitWord(self, ctx:LuashParser.WordContext):
        pass


    # Enter a parse tree produced by LuashParser#unquotedPart.
    def enterUnquotedPart(self, ctx:LuashParser.UnquotedPartContext):
        pass

    # Exit a parse tree produced by LuashParser#unquotedPart.
    def exitUnquotedPart(self, ctx:LuashParser.UnquotedPartContext):
        pass


    # Enter a parse tree produced by LuashParser#escapePart.
    def enterEscapePart(self, ctx:LuashParser.EscapePartContext):
        pass

    # Exit a parse tree produced by LuashParser#escapePart.
    def exitEscapePart(self, ctx:LuashParser.EscapePartContext):
        pass


    # Enter a parse tree produced by LuashParser#singleQuotedPart.
    def enterSingleQuotedPart(self, ctx:LuashParser.SingleQuotedPartContext):
        pass

    # Exit a parse tree produced by LuashParser#singleQuotedPart.
    def exitSingleQuotedPart(self, ctx:LuashParser.SingleQuotedPartContext):
        pass


    # Enter a parse tree produced by LuashParser#doubleQuotedPart.
    def enterDoubleQuotedPart(self, ctx:LuashParser.DoubleQuotedPartContext):
        pass

    # Exit a parse tree produced by LuashParser#doubleQuotedPart.
    def exitDoubleQuotedPart(self, ctx:LuashParser.DoubleQuotedPartContext):
        pass


    # Enter a parse tree produced by LuashParser#variablePart.
    def enterVariablePart(self, ctx:LuashParser.VariablePartContext):
        pass

    # Exit a parse tree produced by LuashParser#variablePart.
    def exitVariablePart(self, ctx:LuashParser.VariablePartContext):
        pass


    # Enter a parse tree produced by LuashParser#commandSubPart.
    def enterCommandSubPart(self, ctx:LuashParser.CommandSubPartContext):
        pass

    # Exit a parse tree produced by LuashParser#commandSubPart.
    def exitCommandSubPart(self, ctx:LuashParser.CommandSubPartContext):
        pass



del LuashParser