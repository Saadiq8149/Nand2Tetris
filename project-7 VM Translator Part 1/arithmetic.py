ADD = """@SP
AM=M-1
D=M
A=A-1
M=D+M
"""

SUB = """@SP
AM=M-1
D=M
A=A-1
M=M-D
"""


def eq(label_counter):
    return f"""@SP
AM=M-1
D=M
A=A-1
D=M-D
@TRUE_{label_counter}
D;JEQ
@SP
A=M-1
M=0
@END_{label_counter}
0;JMP
(TRUE_{label_counter})
@SP
A=M-1
M=-1
(END_{label_counter})
"""


def lt(label_counter):
    return f"""@SP
AM=M-1
D=M
A=A-1
D=M-D
@TRUE_{label_counter}
D;JLT
@SP
A=M-1
M=0
@END_{label_counter}
0;JMP
(TRUE_{label_counter})
@SP
A=M-1
M=-1
(END_{label_counter})
"""


def gt(label_counter):
    return f"""@SP
AM=M-1
D=M
A=A-1
D=M-D
@TRUE_{label_counter}
D;JGT
@SP
A=M-1
M=0
@END_{label_counter}
0;JMP
(TRUE_{label_counter})
@SP
A=M-1
M=-1
(END_{label_counter})
"""


AND = """@SP
AM=M-1
D=M
A=A-1
M=D&M
"""


OR = """@SP
AM=M-1
D=M
A=A-1
M=D|M
"""

NOT = """@SP
A=M-1
M=!M
"""

NEG = """@SP
A=M-1
M=-M
"""
