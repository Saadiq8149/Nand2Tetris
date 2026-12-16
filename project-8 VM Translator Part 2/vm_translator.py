import os
import sys

from code_writer import CodeWriter
from parser import Parser
from util import CommandType


def parse_file(code_writer: CodeWriter, vm_filepath):
    parser = Parser(vm_filepath)

    code_writer.set_filename(vm_filepath)
    while parser.has_more_commands():
        parser.advance()
        command_type = parser.command_type()
        match command_type:
            case CommandType.C_ARITHMETIC:
                code_writer.write_arithmetic(parser.arg1())
            case CommandType.C_POP:
                code_writer.write_push_pop(
                    CommandType.C_POP, parser.arg2(), parser.arg3()
                )
            case CommandType.C_PUSH:
                code_writer.write_push_pop(
                    CommandType.C_PUSH, parser.arg2(), parser.arg3()
                )
            case CommandType.C_LABEL:
                code_writer.write_label(parser.arg2())
            case CommandType.C_GOTO:
                code_writer.write_goto(parser.arg2())
            case CommandType.C_IF:
                code_writer.write_if(parser.arg2())
            case CommandType.C_FUNCTION:
                code_writer.write_function(parser.arg2(), parser.arg3())
            case CommandType.C_RETURN:
                code_writer.write_return()
            case CommandType.C_CALL:
                code_writer.write_call(parser.arg2(), parser.arg3())


def main():
    if len(sys.argv) != 2:
        print("USAGE: vm_translator [input].vm")
        sys.exit(1)

    vm_filepath = sys.argv[1]
    if os.path.isfile(vm_filepath):
        asm_filepath = f"{os.path.splitext(vm_filepath)[0]}.asm"
    else:
        folder_name = os.path.basename(os.path.normpath(vm_filepath))
        asm_filepath = os.path.join(vm_filepath, f"{folder_name}.asm")

    code_writer = CodeWriter(asm_filepath)

    if os.path.isdir(vm_filepath):
        code_writer.write_bootstrap()
        vm_files = [file for file in os.listdir(vm_filepath) if file.endswith(".vm")]
        for file in sorted(vm_files):
            parse_file(code_writer, os.path.join(vm_filepath, file))
    else:
        parse_file(code_writer, vm_filepath)
    code_writer.close()


if __name__ == "__main__":
    main()
