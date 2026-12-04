def sum_even(numbers: list) -> int:
    """Return the sum of all even integers in the list.
    Return 0 if the list is empty or has no even numbers.
    """
    # TODO (Commit 2): Implement this function
    sum_num = 0
    for i in numbers:
        if i % 2 == 0:
            sum_num += i
            
    return sum_num



class BankAccount:
    """A simple bank account class."""

    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner
        self.balance = balance 

        # TODO (Commit 3): Store owner and initial balance

        
    def deposit(self, amount: float) -> bool:
        """Add amount to balance if amount > 0 and return True; otherwise return False."""
        if amount > 0:
            self.balance += amount
        else:
            return False
        return True

    def withdraw(self, amount: float) -> bool:
        """Subtract amount from balance if 0 < amount <= balance and return True; otherwise return False."""
        if 0 < amount <= self.balance:
                self.balance -= amount
        else:
            return False
        return True


    def get_balance(self) -> float:
        """Return the current balance."""
        return self.balance
