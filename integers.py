class IntegerDigit:
    """Helper Class for Base 10 Integer Class."""

    VALID_DIGITS = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}

    ADDITION_MATRIX = {0 : [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
                       1 : [1, 2, 3, 4, 5, 6, 7, 8, 9, 0],
                       2 : [2, 3, 4, 5, 6, 7, 8, 9, 0, 1],
                       3 : [3, 4, 5, 6, 7, 8, 9, 0, 1, 2],
                       4 : [4, 5, 6, 7, 8, 9, 0, 1, 2, 3],
                       5 : [5, 6, 7, 8, 9, 0, 1, 2, 3, 4],
                       6 : [6, 7, 8, 9, 0, 1, 2, 3, 4, 5],
                       7 : [7, 8, 9, 0, 1, 2, 3, 4, 5, 6],
                       8 : [8, 9, 0, 1, 2, 3, 4, 5, 6, 7],
                       9 : [9, 0, 1, 2, 3, 4, 5, 6, 7, 8]}
    
    CARRY_MATRIX = {0 : [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                    1 : [0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                    2 : [0, 0, 0, 0, 0, 0, 0, 0, 1, 1],
                    3 : [0, 0, 0, 0, 0, 0, 0, 1, 1, 1],
                    4 : [0, 0, 0, 0, 0, 0, 1, 1, 1, 1],
                    5 : [0, 0, 0, 0, 0, 1, 1, 1, 1, 1],
                    6 : [0, 0, 0, 0, 1, 1, 1, 1, 1, 1],
                    7 : [0, 0, 0, 1, 1, 1, 1, 1, 1, 1],
                    8 : [0, 0, 1, 1, 1, 1, 1, 1, 1, 1],
                    9 : [0, 1, 1, 1, 1, 1, 1, 1, 1, 1]}
    
    def __init__(self, digit):
        digit = int(digit)
        if digit not in self.VALID_DIGITS:
            print(f"Invalid integer digit.")
        self.digit = digit

    def __add__(self, rhs):
        sum = self.ADDITION_MATRIX[self.digit][rhs.digit]
        carry = self.CARRY_MATRIX[self.digit][rhs.digit]
        return IntegerDigit(sum)

class Integer:
    """Base 10 Integer Class."""
    def __init__(self, digits):
        for digit in digits:
            pass

    def __add__(self):
        pass
    def __sub__(self):
        pass
    def __mult__(self):
        pass
    def __trudiv__(self):
        pass
    def __mod__(self):
        pass
    def __pow__(self):
        pass
    def __eq__(self):
        pass
    def __lt__(self):
        pass
    def __ge__(self):
        pass
    def __iadd__(self):
        pass
    def __radd__(self):
        pass

def main():
    res = IntegerDigit(1) + IntegerDigit(4)
    print(res.digit)

if __name__ == "__main__":
    main()