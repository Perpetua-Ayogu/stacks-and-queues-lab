import random


class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        return None if self.is_empty() else self.items.pop(0)

    def peek(self):
        return None if self.is_empty() else self.items[0]

    def is_empty(self):
        return not self.items

    def select_and_announce_winner(self):
        """Announce a random winner and remove entries through that position."""
        if self.is_empty():
            print("No customers in the queue. No winner can be selected.")
            return None

        winner_index = random.randrange(len(self.items))
        winner = self.items[winner_index]
        print(f"Raffle winner: {winner}")
        for _ in range(winner_index + 1):
            print(f"Dequeued: {self.dequeue()}")
        print(f"Customers remaining: {len(self.items)}")
        return winner
