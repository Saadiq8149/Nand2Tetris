from util import CommandType


class Parser:
    def __init__(self, vm_filepath) -> None:
        with open(vm_filepath) as f:
            self.vm_file = [
                line.split("//")[0].strip() for line in f if line.split("//")[0].strip()
            ]
        self.current = None
        self.current_command = []

    def has_more_commands(self):
        return self.current is None or self.current < len(self.vm_file) - 1

    def advance(self):
        if self.current is not None:
            self.current += 1
        else:
            self.current = 0

        self.current_command = self.vm_file[self.current].split()

    def command_type(self):
        first_argument = self.arg1()
        if first_argument == "push":
            return CommandType.C_PUSH
        elif first_argument == "pop":
            return CommandType.C_POP
        elif first_argument in [
            "add",
            "sub",
            "neg",
            "eq",
            "gt",
            "lt",
            "and",
            "or",
            "not",
        ]:
            return CommandType.C_ARITHMETIC
        elif first_argument == "label":
            return CommandType.C_LABEL
        elif first_argument == "goto":
            return CommandType.C_GOTO
        elif first_argument == "if-goto":
            return CommandType.C_IF
        elif first_argument == "function":
            return CommandType.C_FUNCTION
        elif first_argument == "return":
            return CommandType.C_RETURN
        elif first_argument == "call":
            return CommandType.C_CALL

    def arg1(self):
        return self.current_command[0]

    def arg2(self):
        return self.current_command[1]

    def arg3(self):
        return self.current_command[2]
