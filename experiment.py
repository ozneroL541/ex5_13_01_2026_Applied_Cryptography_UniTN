#!/usr/bin/env python3
from challenger import Challenger
from adversary import Adversary

def experiment() -> bool:
    challenger = Challenger()
    adversary = Adversary()
    
    print(f"Starting Experiment b={str(challenger.exp())}")
    
    # Step 1: Adversary sends messages
    m0, m1 = adversary.send_messages()
    
    # Step 2: Challenger encrypts one of the messages
    c = challenger.enc(m0, m1)
    
    # Step 3: Adversary receives ciphertext
    adversary.rcv_cyphertext(c)
    
    # Step 4: Adversary sends query based on ciphertext
    query_c = adversary.send_query_c()
    
    # Step 5: Challenger verifies the query and responds
    response = challenger.vrfy(query_c)
    adversary.rcv_query_response(response)
    
    # Step 6: Adversary makes a guess
    guess = adversary.send_guess()
    
    # Step 7: Challenger checks the guess
    w = challenger.try_g(guess)
    return challenger.b, adversary.guess

def multiple_experiments(n:int) -> float:
    winsb:dict[bool, int] = {True: 0, False: 0}
    count:dict[bool, int] = {True: 0, False: 0}
    for i in range(n):
        print(f"Experiment\t{i+1:5d}/{n:5d}")
        b, a = experiment()
        print('-'*40)
        count[b] += 1
        if a:
            winsb[b] += 1

    w0 = winsb[False] / count[False] if count[False] > 0 else 0
    w1 = winsb[True] / count[True] if count[True] > 0 else 0
    adv = abs(w1 - w0)
    return adv

def main():
    n:int = 1000000
    adv:float = multiple_experiments(n)
    print(f"Adversary advantage: {adv*100:.2f}%")

if __name__ == "__main__":
    main()