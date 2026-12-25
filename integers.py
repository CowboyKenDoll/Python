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

    # Carry from addition matrix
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

    # Greater than matrix
    GT_MATRIX = {0: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                 1: [1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                 2: [1, 1, 0, 0, 0, 0, 0, 0, 0, 0],
                 3: [1, 1, 1, 0, 0, 0, 0, 0, 0, 0],
                 4: [1, 1, 1, 1, 0, 0, 0, 0, 0, 0],
                 5: [1, 1, 1, 1, 1, 0, 0, 0, 0, 0],
                 6: [1, 1, 1, 1, 1, 1, 0, 0, 0, 0],
                 7: [1, 1, 1, 1, 1, 1, 1, 0, 0, 0],
                 8: [1, 1, 1, 1, 1, 1, 1, 1, 0, 0],
                 9: [1, 1, 1, 1, 1, 1, 1, 1, 1, 0]}
    
    def __init__(self, digit):
        digit = int(digit)
        if digit not in self.VALID_DIGITS:
            print(f"Invalid integer digit.")
        self.digit = digit

    # Comparison operators
    # Boolean
    def __eq__(self, rhs):
        return self.digit == rhs.digit
    def __ne__(self, rhs):
        return not self.__eq__(rhs)
    def __gt__(self, rhs):
        gt = self.GT_MATRIX[self.digit][rhs.digit]
        return bool(gt)
    def __ge__(self, rhs):
        return self.__eq__(rhs) or self.__gt__(rhs)
    def __lt__(self, rhs):
        return not self.__ge__(rhs)
    def __le__(self, rhs):
        return not self.__gt__(rhs)

    # Commutative
    def __add__(self, rhs):
        sum = self.ADDITION_MATRIX[self.digit][rhs.digit]
        carry = self.CARRY_MATRIX[self.digit][rhs.digit]
        return {"sum" : sum, "carry" : carry}

    def __sub__(self, rhs):
        pass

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
    x = IntegerDigit(9)
    y = IntegerDigit(9)
    z = x == y
    print(f"{x.digit} == {y.digit} = {z}")
    z = x != y
    print(f"{x.digit} != {y.digit} = {z}")
    z = x > y
    print(f"{x.digit} > {y.digit} = {z}")
    z = x >= y
    print(f"{x.digit} >= {y.digit} = {z}")
    z = x < y
    print(f"{x.digit} < {y.digit} = {z}")
    z = x <= y
    print(f"{x.digit} <= {y.digit} = {z}")
    res = x + y
    print(res["sum"], res["carry"])

if __name__ == "__main__":
    main()