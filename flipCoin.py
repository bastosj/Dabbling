import random

n = 20
experiments = 100


def flipCoin():
    # Initialize an empty list to store the sequence of coin flips
    coin_sequence = []

    # Simulate flipping the coin 100 times
    for _ in range(n):
        # Generate a random number between 0 and 1
        result = random.randint(0, 1)
        
        # Append the corresponding letter (H for heads, T for tails) to the sequence
        if result == 0:
            coin_sequence.append('H')
        else:
            coin_sequence.append('T')

    # Output the entire sequence
    return coin_sequence

def resultFlip():
  
    aliceWins = 0
    bobWins = 0
    ties = 0

    for i in range(experiments):
        alicePoints = 0
        bobPoints = 0
        gameMessage = ""

        coin_sequence = flipCoin()
        # Identify patterns in the sequence and increment variables accordingly
        for i in range(len(coin_sequence) - 1):  # Iterate through the sequence, excluding the last element
            if coin_sequence[i] == 'H' and coin_sequence[i + 1] == 'H':
                alicePoints += 1
            elif coin_sequence[i] == 'H' and coin_sequence[i + 1] == 'T':
                bobPoints += 1
        
        #print(coin_sequence)
        if alicePoints > bobPoints: 
            gameMessage = "Alice wins"
            aliceWins += 1
        elif alicePoints < bobPoints: 
            gameMessage = "Bob wins"
            bobWins += 1
        else: 
            gameMessage = "Tie"
            ties+=1
        #print("Alice points: " + str(alicePoints))
        #print("Bob points: " + str(bobPoints))



    print("Alice wins: " + str(aliceWins))
    print("Bob wins: " + str(bobWins))
    print("Ties: " + str(ties))



resultFlip()


    
