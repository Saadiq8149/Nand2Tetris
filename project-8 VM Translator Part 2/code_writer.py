import os

import arithmetic
import function
import push_pop
from util import CommandType


class CodeWriter:
    def __init__(self, asm_filepath) -> None:
        self.asm_file = open(asm_filepath, "w")
        self.label_counter = 0
        self.current_function = None
        self.vm_filename = "Sys"

    def set_filename(self, vm_filepath):
        self.vm_filename = os.path.splitext(os.path.basename(vm_filepath))[0]
        self.current_function = None

    def write_bootstrap(self):
        self.asm_file.write("//bootstrap\n")
        self.asm_file.write("@256\nD=A\n@SP\nM=D\n")
        self.write_call("Sys.init", 0)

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
                    self.asm_file.write(push_pop.push_static(index, self.vm_filename))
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
                    self.asm_file.write(push_pop.pop_static(index, self.vm_filename))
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

    def _get_assembly_label(self, label):
        return f"{self.current_function or self.vm_filename}${label}"

    def write_label(self, label):
        self.asm_file.write(f"//label {label}\n")
        label = self._get_assembly_label(label)
        self.asm_file.write(f"({label})\n")

    def write_goto(self, label):
        self.asm_file.write(f"//goto {label}\n")
        label = self._get_assembly_label(label)
        self.asm_file.write(f"@{label}\n0;JMP\n")

    def write_if(self, label):
        self.asm_file.write(f"//if-goto {label}\n")
        label = self._get_assembly_label(label)
        self.asm_file.write(f"@SP\nAM=M-1\nD=M\n@{label}\nD;JNE\n")

    def write_function(self, function_name, num_vars):
        self.current_function = function_name
        self.asm_file.write(f"//function {function_name} {num_vars}\n")
        self.asm_file.write(f"({function_name})\n")
        self.asm_file.write(function.init_function(self.label_counter, num_vars))
        self.label_counter += 1

    def write_return(self):
        self.asm_file.write("//return\n")
        self.asm_file.write(function.RETURN)

    def write_call(self, function_name, num_vars):
        self.asm_file.write(f"//call {function_name} {num_vars}\n")
        self.asm_file.write(function.call(self.label_counter, function_name, num_vars))
        self.label_counter += 1

    def close(self):
        self.asm_file.close()
