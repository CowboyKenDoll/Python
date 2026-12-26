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

    # "Carry from addition" matrix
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

    SUBTRACTION_MATRIX = {0 : [0, 9, 8, 7, 6, 5, 4, 3, 2, 1],
                          1 : [1, 0, 9, 8, 7, 6, 5, 4, 3, 2],
                          2 : [2, 1, 0, 9, 8, 7, 6, 5, 4, 3],
                          3 : [3, 2, 1, 0, 9, 8, 7, 6, 5, 4],
                          4 : [4, 3, 2, 1, 0, 9, 8, 7, 6, 5],
                          5 : [5, 4, 3, 2, 1, 0, 9, 8, 7, 6],
                          6 : [6, 5, 4, 3, 2, 1, 0, 9, 8, 7],
                          7 : [7, 6, 5, 4, 3, 2, 1, 0, 9, 8],
                          8 : [8, 7, 6, 5, 4, 3, 2, 1, 0, 9],
                          9 : [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]}

    # "Borrow for subtraction" matrix
    BORROW_MATRIX = {0 : [0, 1, 1, 1, 1, 1, 1, 1, 1, 1],
                     1 : [0, 0, 1, 1, 1, 1, 1, 1, 1, 1],
                     2 : [0, 0, 0, 1, 1, 1, 1, 1, 1, 1],
                     3 : [0, 0, 0, 0, 1, 1, 1, 1, 1, 1],
                     4 : [0, 0, 0, 0, 0, 1, 1, 1, 1, 1],
                     5 : [0, 0, 0, 0, 0, 0, 1, 1, 1, 1],
                     6 : [0, 0, 0, 0, 0, 0, 0, 1, 1, 1],
                     7 : [0, 0, 0, 0, 0, 0, 0, 0, 1, 1],
                     8 : [0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                     9 : [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],}

    # "Equal to" matrix
    EQ_MATRIX = {0: [1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                 1: [0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
                 2: [0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
                 3: [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
                 4: [0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
                 5: [0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
                 6: [0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
                 7: [0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
                 8: [0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
                 9: [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}

    # "Greater than" matrix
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

    # Constructor
    def __init__(self, digit):
        digit = int(digit)
        if digit not in self.VALID_DIGITS:
            print(f"Invalid integer digit.")
        self.digit = digit

    # Print() and string representation
    def __repr__(self):
        return f"{self.digit}"

    # Comparison operators
    # Boolean
    def __eq__(self, rhs):
        eq_digit = self.EQ_MATRIX[self.digit][rhs.digit]
        return eq_digit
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
        return IntegerDigit(sum)
    # Returns the "carry" (remainder) from addition
    def __mod__(self, rhs):
        carry = self.CARRY_MATRIX[self.digit][rhs.digit]
        return IntegerDigit(carry)
    def __sub__(self, rhs):
        pass

class Integer:
    """Base 10 Integer Class."""
    def __init__(self, digits):
        for digit in digits:
            pass

    # Print() and string representation
    def __repr__(self):
        if self.signed:
            return f"-{self.digit}"
        return f"{self.digit}"

    # Comparison operators
    # Boolean
    def __eq__(self, rhs):
        eq_sign = (not self.signed and not rhs.signed) or (self.signed and rhs.signed) # both positive or both negative
        eq_digit = self.EQ_MATRIX[self.digit][rhs.digit]
        return eq_sign and bool(eq_digit)
    def __ne__(self, rhs):
        return not self.__eq__(rhs)
    def __gt__(self, rhs):
        # Different signs
        # + and -
        if not self.signed and rhs.signed:
            return True
        # - and +
        if self.signed and not rhs.signed:
            return False
        # Same signs
        gt = self.GT_MATRIX[self.digit][rhs.digit]
        # + and +
        if not self.signed and not rhs.signed:
            return bool(gt)
        # - and -
        else:
            return not bool(gt)
    def __ge__(self, rhs):
        return self.__eq__(rhs) or self.__gt__(rhs)
    def __lt__(self, rhs):
        return not self.__ge__(rhs)
    def __le__(self, rhs):
        return not self.__gt__(rhs)

    # Commutative
    def __add__(self, rhs):
        # Different signs
        # + and -
        if not self.signed and rhs.signed:
            self.__sub__(rhs)
        # - and +
        if self.signed and not rhs.signed:
            pass
        # Same signs
        # + and +
        sum = self.ADDITION_MATRIX[self.digit][rhs.digit]
        if not self.signed and not rhs.signed:
            positive_sum = IntegerDigit(sum)
            return positive_sum
        # - and -
        else:
            negative_sum = IntegerDigit(sum)
            negative_sum.signed = True
            return negative_sum
    # Returns the "carry" (remainder) from addition
    def __mod__(self, rhs):
        carry = self.CARRY_MATRIX[self.digit][rhs.digit]
        return IntegerDigit(carry)
    def __sub__(self, rhs):
        pass

def main():
    x = IntegerDigit(-2)
    y = IntegerDigit(-9)
    z = x == y
    print(f"{x} == {y} = {z}")
    z = x != y
    print(f"{x} != {y} = {z}")
    z = x > y
    print(f"{x} > {y} = {z}")
    z = x >= y
    print(f"{x} >= {y} = {z}")
    z = x < y
    print(f"{x} < {y} = {z}")
    z = x <= y
    print(f"{x} <= {y} = {z}")
    res = x + y
    print(res["sum"], res["carry"])
    w = IntegerDigit(-1)

if __name__ == "__main__":
    main()