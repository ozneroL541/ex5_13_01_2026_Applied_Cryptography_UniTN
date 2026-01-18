#!/usr/bin/env python3
import random
from bits import Bits
from ex5 import Cipher

class Challenger:
    def __init__(self, key_length:int = 3, b:bool = None,):
        self.c = Cipher(key_length)
        self.b:bool = b
        if self.b is None:
            self.b = bool(random.getrandbits(1))

    def exp(self) -> str:
        if self.b:
            return '1'
        else:
            return '0'
    def __str__(self) -> str:
        return f"Challenger(b={self.exp()})"
    
    def enc(self, m0:Bits|str, m1:Bits|str) -> Bits:
        if isinstance(m0, str):
            m0 = Bits(m0)
        if isinstance(m1, str):
            m1 = Bits(m1)
        c:Bits = None
        if self.b:
            c = self.c.enc(m1)
        else:
            c = self.c.enc(m0)
        print(f"Challenger ciphertext: c={str(c)}")
        return c
        
    def vrfy(self, ciphertext:Bits|str) -> bool:
        if isinstance(ciphertext, str):
            ciphertext = Bits(ciphertext)
        a:bool = self.c.vrfy(ciphertext)
        print(f"Challenger verification: {'accept' if a else 'reject'}")
        return a
    
    def guess(self, g:bool|str|int) -> bool:
        return g == self.b
    
    def try_g(self, guess:bool|str|int) -> bool:
        if isinstance(guess, str):
            g: bool = guess == '1'
        elif isinstance(guess, int):
            g: bool = guess != 0
        else:
            g: bool = guess
        result:bool = self.guess(g)
        if result:
            print("Adversary Wins!")
        else:
            print("Adversary Loses!")
        return result
