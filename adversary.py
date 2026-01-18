#!/bin/python3

from bits import Bits


class Adversary:
    def __init__(self):
        self.m0:Bits = Bits('00')
        self.m1:Bits = Bits('10')
        self.c:Bits = None
        self.guess:bool = None

    def send_messages(self) -> tuple[Bits, Bits]:
        print(f"Adversary messages: m0={str(self.m0)}, m1={str(self.m1)}")
        return (self.m0, self.m1)
    
    def rcv_cyphertext(self, c:Bits) -> None:
        self.c = c

    def send_query_c(self) -> Bits:
        if self.c is None:
            print("Ciphertext not received yet")
        query:Bits = Bits()
        query.bits = self.c.bits[:2]  # Take first two bits
        print(f"Adversary query: c={str(query)}")
        return query
    
    def rcv_query_response(self, response:bool) -> None:
        if response:
            self.guess = False  # Guess m0
        else:
            self.guess = True   # Guess m1
        
    def send_guess(self) -> bool:
        if self.guess is None:
            print("No guess made so far")
        print(f"Adversary guess: b={'1' if self.guess else '0'}")
        return self.guess
