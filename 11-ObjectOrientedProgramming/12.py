class Statistics:
    def __init__(self):
        self.numbers = []

    def add_number(self, number=None):
        if number is None:
            number = float(input("Enter a number: "))
        self.numbers.append(number)

    def display_numbers(self):
        print("Numbers:", " ".join(str(n) for n in self.numbers))

    def greatest(self):
        return max(self.numbers) if self.numbers else None

    def smallest(self):
        return min(self.numbers) if self.numbers else None

    def arithmetic_mean(self):
        return sum(self.numbers) / len(self.numbers) if self.numbers else None

    def median(self):
        if not self.numbers:
            return None
        s = sorted(self.numbers)
        mid = len(s) // 2
        if len(s) % 2 == 1:
            return s[mid]
        return (s[mid - 1] + s[mid]) / 2

    def print_statistics(self):
        print(f"Minimum:         {self.smallest()}")
        print(f"Maximum:         {self.greatest()}")
        print(f"Arithmetic mean: {self.arithmetic_mean():.2f}")
        print(f"Median:          {self.median()}")


def main():
    stats = Statistics()
    for n in [12, 37, 6, 9, 17]:
        stats.add_number(n)

    stats.display_numbers()
    stats.print_statistics()


if __name__ == "__main__":
    main()
