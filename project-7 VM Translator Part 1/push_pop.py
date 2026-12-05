PUSH_D = """@SP
A=M
M=D
@SP
M=M+1
"""

POP_D = """@SP
AM=M-1
D=M
"""


def push_memory_segment(segment, index):
    return f"""@{index}
D=A
@{segment}
A=D+M
D=M
{PUSH_D}"""


def pop_memory_segment(segment, index):
    return f"""@{index}
D=A
@{segment}
D=D+M
@R13
M=D
@SP
AM=M-1
D=M
@R13
A=M
M=D
"""


def push_constant(x):
    return f"@{x}\nD=A\n{PUSH_D}"


def push_static(index, filename):
    return f"@{filename}.{index}\nD=M\n{PUSH_D}"


def pop_static(index, filename):
    return f"{POP_D}@{filename}.{index}\nM=D\n"


def push_temp(index):
    return f"@{5 + int(index)}\nD=M\n{PUSH_D}"


def pop_temp(index):
    return f"{POP_D}@{5 + int(index)}\nM=D\n"


def push_pointer(index):
    reg = "THIS" if str(index) == "0" else "THAT"
    return f"@{reg}\nD=M\n{PUSH_D}"


def pop_pointer(index):
    reg = "THIS" if str(index) == "0" else "THAT"
    return f"{POP_D}@{reg}\nM=D\n"
