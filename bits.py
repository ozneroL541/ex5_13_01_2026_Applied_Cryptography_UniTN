#!/usr/bin/env python3
import random

def to_bool_list(value:str) -> list[bool]:
    bl:list[bool] = []
    for char in value:
        if char == '1':
            bl.append(True)
        elif char == '0':
            bl.append(False)
        else:
            raise ValueError("Invalid character in bit string")
    return bl

def get_random_bits(length:int) -> list[bool]:
    bits:list[bool] = []
    for i in range(length):
        bits.append(bool(random.getrandbits(1)))
    return bits


class Bits:
    def __init__(self, value:str = ''):
        self.bits:list[bool] = to_bool_list(value)

    def to_random_bits(self):
        self.bits = get_random_bits(len(self.bits))

    def __str__(self) -> str:
        return ''.join(['1' if bit else '0' for bit in self.bits])

    def xor(self, other:'Bits') -> 'Bits':
        length:int = min(len(self.bits), len(other.bits))
        result_bits:list[bool] = []
        for i in range(length):
            result_bits.append(self.bits[i] != other.bits[i])  # XOR operation
            result:Bits = Bits()
            result.bits = result_bits
        return result

    def concat(self, other:'Bits') -> 'Bits':
        result:Bits = Bits()
        result.bits = self.bits + other.bits
        return result

    def parity(self) -> Bits:
        count:int = sum(1 for bit in self.bits if bit)
        bit:Bits = Bits('0' if count % 2 == 0 else '1')
        return bit

    def lsb(self) -> Bits:
        if len(self.bits) == 0:
            raise ValueError("Bits object is empty")
        bit:Bits = Bits('')
        bit.bits = [self.bits[-1]]
        return bit

    def drop_lsb(self) -> 'Bits':
        if len(self.bits) == 0:
            raise ValueError("Bits object is empty")
        result:Bits = Bits('')
        result.bits = self.bits[:-1]
        return result
    
    def __eq__(self, other:'Bits') -> bool:
        return self.bits == other.bits
