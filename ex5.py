#!/bin/python3
from bits import Bits

class Cipher:
    '''
    This cipher is insecure.
    It encrypts by appending a parity bit to the plaintext and then XORing
    with a random key.
    It verifies by reversing the XOR and checking the parity bit.
    '''
    def __init__(self, key_length:int = 8):
        self.key:Bits = Bits('0' * key_length)
        self.key.to_random_bits()

    def enc(self, plaintext:Bits) -> Bits:
        p = plaintext.concat(plaintext.parity())
        c:Bits = p.xor(self.key)
        return c
    
    def vrfy(self, ciphertext:Bits) -> bool:
        pt_p:Bits = ciphertext.xor(self.key)
        lsb = pt_p.lsb()
        pt = pt_p.drop_lsb()
        return pt.parity() == lsb
