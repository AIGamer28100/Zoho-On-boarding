from __future__ import annotations

from dataclasses import dataclass, field
from test.test import add
from typing import Any


@dataclass()
class Transaction:

    value: int
    status: str = field(repr=False, default="Processing")
    method: str = field(init=False)

    def __post_init__(self):
        print("Inside __post_init__ method")
        self.method = "<Withdrawal>" if self.value < 0 else "<Credit>"
        self.value = abs(self.value)

    def __setitem__(self, key, value: str):
        if key == "status":
            if value == "f":
                self.status = "Failed"
            elif value == "s":
                self.status = "Successful"
            else:
                self.status = "Processing"
                self.method = ""

    def __str__(self):
        return f"""Transaction of Rs.{self.value}
    is {self.status}  {self.method}"""

    def __repr__(self):
        return f"{self.value}"


class BankRecord:
    def __init__(self, name):
        print("__inti__ method called")
        print("-" * 100, end="\n\n")
        self.record: dict[str, Any] = {
            "name": name,
            "balance": 0,
            "transaction": list(),
        }

        self.last_transaction: Transaction = None
        self.old_balance: int = 0

    def __enter__(self):
        print("__enter__ method called!!")
        print("-" * 100, end="\n\n")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print(exc_type, exc_value, traceback)
        print("__exit__ method called!!")
        print("-" * 100, end="\n\n")

    def __getitem__(self, key):
        if key not in self.record.keys():
            self.__missing__(key)
        return self.record[key]

    def __setitem__(self, key, new_value):
        if (
            key == "balance"
            and new_value is not None
            and add(new_value, self.get_balance()) >= 0
        ):
            self.record[key] = add(self.record[key], new_value)

        elif key == "transaction" and new_value is not None:
            if add(new_value, self.old_balance) >= 0:
                self.last_transaction = Transaction(new_value)
                self.old_balance = self.get_balance()
                self.last_transaction["status"] = "s"
            else:
                self.last_transaction = Transaction(new_value)
                self.last_transaction["status"] = "f"

            self.record[key].append(self.last_transaction)

    def __missing__(self, key):
        self.record[key] = f"{key} : Key Not Found"

    def get_balance(self):
        return self.__getitem__("balance")

    def update_balance(self, new_balance):
        self["balance"] = new_balance
        self["transaction"] = new_balance

    def get_transactions(self) -> Transaction:
        return self.__getitem__("transaction")

    def num_transactions(self):
        return len(self.record["transaction"])

    def __len__(self):
        return len(self.record["transaction"])

    def __call__(self, *args, **kwargs):
        print("The new balance is : " + str(self.get_balance()))
        print("The no. of transactions are: " + str(self.num_transactions()))
        print("The Last Transaction is : " + str(self.last_transaction))
        print("-" * 100, end="\n\n")

    def __iter__(self):
        self.counter = 0
        return self

    def __next__(self):
        if self.counter < self.num_transactions():
            result = self["transaction"][self.counter]
            self.counter += 1
            return result
        else:
            raise StopIteration


if __name__ == "__main__":
    with BankRecord("Sam") as sam:
        # amount = int(input("\n\nEnter Amount
        # (press any non number to Exit/ undo to revert transaction): \n"))
        amount = int(100)
        sam.update_balance(amount)
        sam()
        print(0 in sam)

    sam.update_balance("end")
    print("Balances Missing Key : ", sam["balances"])
    sam()

    for transaction in sam:
        print(transaction)

    print("-" * 100, end="\n\n\n")

    try:
        print(next(sam))
    except StopIteration:
        print("End of Transactions")
    except Exception as e:
        print(e)

    # Different forms of initializing List.
    # list_of_tuples = list()
    # list_of_tuples = []
    # list_of_tuples = [5]*10
    list_of_tuples = [(1, 2), (3, 6), (5, 1)]
    print("Unsorted List :", list_of_tuples)
    sorted_list = sorted(list_of_tuples, key=lambda x: x[1])
    print("Sorted List base on the second value :", sorted_list)

    print("*" * 100, "\n")
