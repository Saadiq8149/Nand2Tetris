import os
import sys
from enum import Enum

import arithmetic
import push_pop


class CommandType(Enum):
    C_ARITHMETIC = 0
    C_PUSH = 1
    C_POP = 2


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

    def arg1(self):
        return self.current_command[0]

    def arg2(self):
        return self.current_command[1]


class CodeWriter:
    def __init__(self, asm_filepath) -> None:
        self.asm_filename = os.path.splitext(os.path.basename(asm_filepath))[0]
        self.asm_file = open(asm_filepath, "w")
        self.label_counter = 0

    def write_arithmetic(self, command):
        self.asm_file.write(f"//{command}\n")
        match command:
            case "add":
                self.asm_file.write(arithmetic.ADD)
            case "sub":
                self.asm_file.write(arithmetic.SUB)
            case "eq":
                self.asm_file.write(arithmetic.cmp(self.label_counter, "JEQ"))
                self.label_counter += 1
            case "lt":
                self.asm_file.write(arithmetic.cmp(self.label_counter, "JLT"))
                self.label_counter += 1
            case "gt":
                self.asm_file.write(arithmetic.cmp(self.label_counter, "JGT"))
                self.label_counter += 1
            case "and":
                self.asm_file.write(arithmetic.AND)
            case "or":
                self.asm_file.write(arithmetic.OR)
            case "not":
                self.asm_file.write(arithmetic.NOT)
            case "neg":
                self.asm_file.write(arithmetic.NEG)

    def write_push_pop(self, command, segment, index):
        self.asm_file.write(
            f"//{'push' if command == CommandType.C_PUSH else 'pop'} {segment} {index}\n"
        )
        if command == CommandType.C_PUSH:
            match segment:
                case "constant":
                    self.asm_file.write(push_pop.push_constant(index))
                case "static":
                    self.asm_file.write(push_pop.push_static(index, self.asm_filename))
                case "local":
                    self.asm_file.write(push_pop.push_memory_segment("LCL", index))
                case "argument":
                    self.asm_file.write(push_pop.push_memory_segment("ARG", index))
                case "this":
                    self.asm_file.write(push_pop.push_memory_segment("THIS", index))
                case "that":
                    self.asm_file.write(push_pop.push_memory_segment("THAT", index))
                case "temp":
                    self.asm_file.write(push_pop.push_temp(index))
                case "pointer":
                    self.asm_file.write(push_pop.push_pointer(index))
        else:
            match segment:
                case "static":
                    self.asm_file.write(push_pop.pop_static(index, self.asm_filename))
                case "local":
                    self.asm_file.write(push_pop.pop_memory_segment("LCL", index))
                case "argument":
                    self.asm_file.write(push_pop.pop_memory_segment("ARG", index))
                case "this":
                    self.asm_file.write(push_pop.pop_memory_segment("THIS", index))
                case "that":
                    self.asm_file.write(push_pop.pop_memory_segment("THAT", index))
                case "temp":
                    self.asm_file.write(push_pop.pop_temp(index))
                case "pointer":
                    self.asm_file.write(push_pop.pop_pointer(index))

    def close(self):
        self.asm_file.close()


def main():
    if len(sys.argv) != 2:
        print("USAGE: vm_translator [input].vm")
        sys.exit(1)

    vm_filepath = sys.argv[1]
    asm_filepath = f"{os.path.splitext(vm_filepath)[0]}.asm"

    parser = Parser(vm_filepath)
    code_writer = CodeWriter(asm_filepath)
    while parser.has_more_commands():
        parser.advance()
        command_type = parser.command_type()
        match command_type:
            case CommandType.C_ARITHMETIC:
                code_writer.write_arithmetic(parser.arg1())
            case CommandType.C_POP:
                code_writer.write_push_pop(
                    CommandType.C_POP, parser.arg2(), parser.current_command[2]
                )
            case CommandType.C_PUSH:
                code_writer.write_push_pop(
                    CommandType.C_PUSH, parser.arg2(), parser.current_command[2]
                )

    code_writer.close()


if __name__ == "__main__":
    main()
