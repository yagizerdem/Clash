# Generated from Luash.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,27,88,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,1,0,3,0,18,8,0,1,0,3,0,21,8,0,1,0,1,0,3,0,25,8,0,1,0,3,
        0,28,8,0,5,0,30,8,0,10,0,12,0,33,9,0,1,0,1,0,1,1,1,1,1,2,1,2,1,2,
        3,2,42,8,2,1,2,5,2,45,8,2,10,2,12,2,48,9,2,1,3,1,3,1,3,1,3,3,3,54,
        8,3,5,3,56,8,3,10,3,12,3,59,9,3,1,4,1,4,3,4,63,8,4,1,5,1,5,3,5,67,
        8,5,1,5,1,5,3,5,71,8,5,1,6,4,6,74,8,6,11,6,12,6,75,1,7,1,7,1,7,1,
        7,1,7,1,7,1,7,1,7,3,7,86,8,7,1,7,0,0,8,0,2,4,6,8,10,12,14,0,3,2,
        0,14,14,16,16,2,0,1,8,11,13,1,0,9,10,100,0,17,1,0,0,0,2,36,1,0,0,
        0,4,38,1,0,0,0,6,49,1,0,0,0,8,62,1,0,0,0,10,70,1,0,0,0,12,73,1,0,
        0,0,14,85,1,0,0,0,16,18,5,17,0,0,17,16,1,0,0,0,17,18,1,0,0,0,18,
        20,1,0,0,0,19,21,3,4,2,0,20,19,1,0,0,0,20,21,1,0,0,0,21,31,1,0,0,
        0,22,24,3,2,1,0,23,25,5,17,0,0,24,23,1,0,0,0,24,25,1,0,0,0,25,27,
        1,0,0,0,26,28,3,4,2,0,27,26,1,0,0,0,27,28,1,0,0,0,28,30,1,0,0,0,
        29,22,1,0,0,0,30,33,1,0,0,0,31,29,1,0,0,0,31,32,1,0,0,0,32,34,1,
        0,0,0,33,31,1,0,0,0,34,35,5,0,0,1,35,1,1,0,0,0,36,37,7,0,0,0,37,
        3,1,0,0,0,38,46,3,6,3,0,39,41,5,15,0,0,40,42,5,17,0,0,41,40,1,0,
        0,0,41,42,1,0,0,0,42,43,1,0,0,0,43,45,3,6,3,0,44,39,1,0,0,0,45,48,
        1,0,0,0,46,44,1,0,0,0,46,47,1,0,0,0,47,5,1,0,0,0,48,46,1,0,0,0,49,
        57,3,8,4,0,50,56,3,10,5,0,51,53,5,17,0,0,52,54,3,8,4,0,53,52,1,0,
        0,0,53,54,1,0,0,0,54,56,1,0,0,0,55,50,1,0,0,0,55,51,1,0,0,0,56,59,
        1,0,0,0,57,55,1,0,0,0,57,58,1,0,0,0,58,7,1,0,0,0,59,57,1,0,0,0,60,
        63,3,12,6,0,61,63,3,10,5,0,62,60,1,0,0,0,62,61,1,0,0,0,63,9,1,0,
        0,0,64,66,7,1,0,0,65,67,5,17,0,0,66,65,1,0,0,0,66,67,1,0,0,0,67,
        68,1,0,0,0,68,71,3,12,6,0,69,71,7,2,0,0,70,64,1,0,0,0,70,69,1,0,
        0,0,71,11,1,0,0,0,72,74,3,14,7,0,73,72,1,0,0,0,74,75,1,0,0,0,75,
        73,1,0,0,0,75,76,1,0,0,0,76,13,1,0,0,0,77,86,5,25,0,0,78,86,5,24,
        0,0,79,86,5,23,0,0,80,86,5,18,0,0,81,86,5,19,0,0,82,86,5,20,0,0,
        83,86,5,21,0,0,84,86,5,22,0,0,85,77,1,0,0,0,85,78,1,0,0,0,85,79,
        1,0,0,0,85,80,1,0,0,0,85,81,1,0,0,0,85,82,1,0,0,0,85,83,1,0,0,0,
        85,84,1,0,0,0,86,15,1,0,0,0,15,17,20,24,27,31,41,46,53,55,57,62,
        66,70,75,85
    ]

class LuashParser ( Parser ):

    grammarFileName = "Luash.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'<'", "'>'", "'>>'", "'>|'", "'&>'", 
                     "'&>>'", "'<&'", "'>&'", "'<&-'", "'>&-'", "'<<'", 
                     "'<<-'", "'<<<'", "';'", "'|'", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "'$'", "'&'" ]

    symbolicNames = [ "<INVALID>", "INPUT", "OUTPUT", "APPEND", "CLOBBER", 
                      "OUTPUT_ALL", "APPEND_ALL", "DUP_INPUT", "DUP_OUTPUT", 
                      "CLOSE_INPUT", "CLOSE_OUTPUT", "HEREDOC", "HEREDOC_STRIP", 
                      "HERESTRING", "SEMI", "PIPE", "NEWLINE", "WS", "ESCAPE", 
                      "SINGLE_QUOTED", "DOUBLE_QUOTED", "VARIABLE", "COMMAND_SUB", 
                      "DOLLAR", "AMP", "UNQUOTED", "UNCLOSED_BRACE", "ERROR_CHAR" ]

    RULE_script = 0
    RULE_separator = 1
    RULE_pipeline = 2
    RULE_command = 3
    RULE_element = 4
    RULE_redirection = 5
    RULE_word = 6
    RULE_wordPart = 7

    ruleNames =  [ "script", "separator", "pipeline", "command", "element", 
                   "redirection", "word", "wordPart" ]

    EOF = Token.EOF
    INPUT=1
    OUTPUT=2
    APPEND=3
    CLOBBER=4
    OUTPUT_ALL=5
    APPEND_ALL=6
    DUP_INPUT=7
    DUP_OUTPUT=8
    CLOSE_INPUT=9
    CLOSE_OUTPUT=10
    HEREDOC=11
    HEREDOC_STRIP=12
    HERESTRING=13
    SEMI=14
    PIPE=15
    NEWLINE=16
    WS=17
    ESCAPE=18
    SINGLE_QUOTED=19
    DOUBLE_QUOTED=20
    VARIABLE=21
    COMMAND_SUB=22
    DOLLAR=23
    AMP=24
    UNQUOTED=25
    UNCLOSED_BRACE=26
    ERROR_CHAR=27

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ScriptContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(LuashParser.EOF, 0)

        def WS(self, i:int=None):
            if i is None:
                return self.getTokens(LuashParser.WS)
            else:
                return self.getToken(LuashParser.WS, i)

        def pipeline(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(LuashParser.PipelineContext)
            else:
                return self.getTypedRuleContext(LuashParser.PipelineContext,i)


        def separator(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(LuashParser.SeparatorContext)
            else:
                return self.getTypedRuleContext(LuashParser.SeparatorContext,i)


        def getRuleIndex(self):
            return LuashParser.RULE_script

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterScript" ):
                listener.enterScript(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitScript" ):
                listener.exitScript(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitScript" ):
                return visitor.visitScript(self)
            else:
                return visitor.visitChildren(self)




    def script(self):

        localctx = LuashParser.ScriptContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_script)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 17
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==17:
                self.state = 16
                self.match(LuashParser.WS)


            self.state = 20
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 66863102) != 0):
                self.state = 19
                self.pipeline()


            self.state = 31
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==14 or _la==16:
                self.state = 22
                self.separator()
                self.state = 24
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==17:
                    self.state = 23
                    self.match(LuashParser.WS)


                self.state = 27
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 66863102) != 0):
                    self.state = 26
                    self.pipeline()


                self.state = 33
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 34
            self.match(LuashParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SeparatorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def SEMI(self):
            return self.getToken(LuashParser.SEMI, 0)

        def NEWLINE(self):
            return self.getToken(LuashParser.NEWLINE, 0)

        def getRuleIndex(self):
            return LuashParser.RULE_separator

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSeparator" ):
                listener.enterSeparator(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSeparator" ):
                listener.exitSeparator(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSeparator" ):
                return visitor.visitSeparator(self)
            else:
                return visitor.visitChildren(self)




    def separator(self):

        localctx = LuashParser.SeparatorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_separator)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 36
            _la = self._input.LA(1)
            if not(_la==14 or _la==16):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PipelineContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def command(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(LuashParser.CommandContext)
            else:
                return self.getTypedRuleContext(LuashParser.CommandContext,i)


        def PIPE(self, i:int=None):
            if i is None:
                return self.getTokens(LuashParser.PIPE)
            else:
                return self.getToken(LuashParser.PIPE, i)

        def WS(self, i:int=None):
            if i is None:
                return self.getTokens(LuashParser.WS)
            else:
                return self.getToken(LuashParser.WS, i)

        def getRuleIndex(self):
            return LuashParser.RULE_pipeline

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPipeline" ):
                listener.enterPipeline(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPipeline" ):
                listener.exitPipeline(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPipeline" ):
                return visitor.visitPipeline(self)
            else:
                return visitor.visitChildren(self)




    def pipeline(self):

        localctx = LuashParser.PipelineContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_pipeline)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 38
            self.command()
            self.state = 46
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==15:
                self.state = 39
                self.match(LuashParser.PIPE)
                self.state = 41
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==17:
                    self.state = 40
                    self.match(LuashParser.WS)


                self.state = 43
                self.command()
                self.state = 48
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CommandContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def element(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(LuashParser.ElementContext)
            else:
                return self.getTypedRuleContext(LuashParser.ElementContext,i)


        def redirection(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(LuashParser.RedirectionContext)
            else:
                return self.getTypedRuleContext(LuashParser.RedirectionContext,i)


        def WS(self, i:int=None):
            if i is None:
                return self.getTokens(LuashParser.WS)
            else:
                return self.getToken(LuashParser.WS, i)

        def getRuleIndex(self):
            return LuashParser.RULE_command

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCommand" ):
                listener.enterCommand(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCommand" ):
                listener.exitCommand(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCommand" ):
                return visitor.visitCommand(self)
            else:
                return visitor.visitChildren(self)




    def command(self):

        localctx = LuashParser.CommandContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_command)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 49
            self.element()
            self.state = 57
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 147454) != 0):
                self.state = 55
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]:
                    self.state = 50
                    self.redirection()
                    pass
                elif token in [17]:
                    self.state = 51
                    self.match(LuashParser.WS)
                    self.state = 53
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,7,self._ctx)
                    if la_ == 1:
                        self.state = 52
                        self.element()


                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 59
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ElementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def word(self):
            return self.getTypedRuleContext(LuashParser.WordContext,0)


        def redirection(self):
            return self.getTypedRuleContext(LuashParser.RedirectionContext,0)


        def getRuleIndex(self):
            return LuashParser.RULE_element

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterElement" ):
                listener.enterElement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitElement" ):
                listener.exitElement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitElement" ):
                return visitor.visitElement(self)
            else:
                return visitor.visitChildren(self)




    def element(self):

        localctx = LuashParser.ElementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_element)
        try:
            self.state = 62
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [18, 19, 20, 21, 22, 23, 24, 25]:
                self.enterOuterAlt(localctx, 1)
                self.state = 60
                self.word()
                pass
            elif token in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]:
                self.enterOuterAlt(localctx, 2)
                self.state = 61
                self.redirection()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RedirectionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return LuashParser.RULE_redirection

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class TargetRedirectionContext(RedirectionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a LuashParser.RedirectionContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def word(self):
            return self.getTypedRuleContext(LuashParser.WordContext,0)

        def INPUT(self):
            return self.getToken(LuashParser.INPUT, 0)
        def OUTPUT(self):
            return self.getToken(LuashParser.OUTPUT, 0)
        def APPEND(self):
            return self.getToken(LuashParser.APPEND, 0)
        def CLOBBER(self):
            return self.getToken(LuashParser.CLOBBER, 0)
        def OUTPUT_ALL(self):
            return self.getToken(LuashParser.OUTPUT_ALL, 0)
        def APPEND_ALL(self):
            return self.getToken(LuashParser.APPEND_ALL, 0)
        def DUP_INPUT(self):
            return self.getToken(LuashParser.DUP_INPUT, 0)
        def DUP_OUTPUT(self):
            return self.getToken(LuashParser.DUP_OUTPUT, 0)
        def HEREDOC(self):
            return self.getToken(LuashParser.HEREDOC, 0)
        def HEREDOC_STRIP(self):
            return self.getToken(LuashParser.HEREDOC_STRIP, 0)
        def HERESTRING(self):
            return self.getToken(LuashParser.HERESTRING, 0)
        def WS(self):
            return self.getToken(LuashParser.WS, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTargetRedirection" ):
                listener.enterTargetRedirection(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTargetRedirection" ):
                listener.exitTargetRedirection(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTargetRedirection" ):
                return visitor.visitTargetRedirection(self)
            else:
                return visitor.visitChildren(self)


    class CloseRedirectionContext(RedirectionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a LuashParser.RedirectionContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def CLOSE_INPUT(self):
            return self.getToken(LuashParser.CLOSE_INPUT, 0)
        def CLOSE_OUTPUT(self):
            return self.getToken(LuashParser.CLOSE_OUTPUT, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCloseRedirection" ):
                listener.enterCloseRedirection(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCloseRedirection" ):
                listener.exitCloseRedirection(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCloseRedirection" ):
                return visitor.visitCloseRedirection(self)
            else:
                return visitor.visitChildren(self)



    def redirection(self):

        localctx = LuashParser.RedirectionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_redirection)
        self._la = 0 # Token type
        try:
            self.state = 70
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1, 2, 3, 4, 5, 6, 7, 8, 11, 12, 13]:
                localctx = LuashParser.TargetRedirectionContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 64
                localctx.op = self._input.LT(1)
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 14846) != 0)):
                    localctx.op = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 66
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==17:
                    self.state = 65
                    self.match(LuashParser.WS)


                self.state = 68
                self.word()
                pass
            elif token in [9, 10]:
                localctx = LuashParser.CloseRedirectionContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 69
                localctx.op = self._input.LT(1)
                _la = self._input.LA(1)
                if not(_la==9 or _la==10):
                    localctx.op = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class WordContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def wordPart(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(LuashParser.WordPartContext)
            else:
                return self.getTypedRuleContext(LuashParser.WordPartContext,i)


        def getRuleIndex(self):
            return LuashParser.RULE_word

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterWord" ):
                listener.enterWord(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitWord" ):
                listener.exitWord(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWord" ):
                return visitor.visitWord(self)
            else:
                return visitor.visitChildren(self)




    def word(self):

        localctx = LuashParser.WordContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_word)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 73 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 72
                self.wordPart()
                self.state = 75 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & 66846720) != 0)):
                    break

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class WordPartContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return LuashParser.RULE_wordPart

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class DoubleQuotedPartContext(WordPartContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a LuashParser.WordPartContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def DOUBLE_QUOTED(self):
            return self.getToken(LuashParser.DOUBLE_QUOTED, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDoubleQuotedPart" ):
                listener.enterDoubleQuotedPart(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDoubleQuotedPart" ):
                listener.exitDoubleQuotedPart(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDoubleQuotedPart" ):
                return visitor.visitDoubleQuotedPart(self)
            else:
                return visitor.visitChildren(self)


    class UnquotedPartContext(WordPartContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a LuashParser.WordPartContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def UNQUOTED(self):
            return self.getToken(LuashParser.UNQUOTED, 0)
        def AMP(self):
            return self.getToken(LuashParser.AMP, 0)
        def DOLLAR(self):
            return self.getToken(LuashParser.DOLLAR, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterUnquotedPart" ):
                listener.enterUnquotedPart(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitUnquotedPart" ):
                listener.exitUnquotedPart(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitUnquotedPart" ):
                return visitor.visitUnquotedPart(self)
            else:
                return visitor.visitChildren(self)


    class EscapePartContext(WordPartContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a LuashParser.WordPartContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ESCAPE(self):
            return self.getToken(LuashParser.ESCAPE, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEscapePart" ):
                listener.enterEscapePart(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEscapePart" ):
                listener.exitEscapePart(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEscapePart" ):
                return visitor.visitEscapePart(self)
            else:
                return visitor.visitChildren(self)


    class CommandSubPartContext(WordPartContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a LuashParser.WordPartContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def COMMAND_SUB(self):
            return self.getToken(LuashParser.COMMAND_SUB, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCommandSubPart" ):
                listener.enterCommandSubPart(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCommandSubPart" ):
                listener.exitCommandSubPart(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCommandSubPart" ):
                return visitor.visitCommandSubPart(self)
            else:
                return visitor.visitChildren(self)


    class VariablePartContext(WordPartContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a LuashParser.WordPartContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def VARIABLE(self):
            return self.getToken(LuashParser.VARIABLE, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterVariablePart" ):
                listener.enterVariablePart(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitVariablePart" ):
                listener.exitVariablePart(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVariablePart" ):
                return visitor.visitVariablePart(self)
            else:
                return visitor.visitChildren(self)


    class SingleQuotedPartContext(WordPartContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a LuashParser.WordPartContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def SINGLE_QUOTED(self):
            return self.getToken(LuashParser.SINGLE_QUOTED, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSingleQuotedPart" ):
                listener.enterSingleQuotedPart(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSingleQuotedPart" ):
                listener.exitSingleQuotedPart(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSingleQuotedPart" ):
                return visitor.visitSingleQuotedPart(self)
            else:
                return visitor.visitChildren(self)



    def wordPart(self):

        localctx = LuashParser.WordPartContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_wordPart)
        try:
            self.state = 85
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [25]:
                localctx = LuashParser.UnquotedPartContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 77
                self.match(LuashParser.UNQUOTED)
                pass
            elif token in [24]:
                localctx = LuashParser.UnquotedPartContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 78
                self.match(LuashParser.AMP)
                pass
            elif token in [23]:
                localctx = LuashParser.UnquotedPartContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 79
                self.match(LuashParser.DOLLAR)
                pass
            elif token in [18]:
                localctx = LuashParser.EscapePartContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 80
                self.match(LuashParser.ESCAPE)
                pass
            elif token in [19]:
                localctx = LuashParser.SingleQuotedPartContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 81
                self.match(LuashParser.SINGLE_QUOTED)
                pass
            elif token in [20]:
                localctx = LuashParser.DoubleQuotedPartContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 82
                self.match(LuashParser.DOUBLE_QUOTED)
                pass
            elif token in [21]:
                localctx = LuashParser.VariablePartContext(self, localctx)
                self.enterOuterAlt(localctx, 7)
                self.state = 83
                self.match(LuashParser.VARIABLE)
                pass
            elif token in [22]:
                localctx = LuashParser.CommandSubPartContext(self, localctx)
                self.enterOuterAlt(localctx, 8)
                self.state = 84
                self.match(LuashParser.COMMAND_SUB)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





