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

    CARRY_FROM_ADDITION_MATRIX = {0 : [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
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

    BORROW_FOR_SUBTRACTION_MATRIX = {0 : [0, 1, 1, 1, 1, 1, 1, 1, 1, 1],
                                     1 : [0, 0, 1, 1, 1, 1, 1, 1, 1, 1],
                                     2 : [0, 0, 0, 1, 1, 1, 1, 1, 1, 1],
                                     3 : [0, 0, 0, 0, 1, 1, 1, 1, 1, 1],
                                     4 : [0, 0, 0, 0, 0, 1, 1, 1, 1, 1],
                                     5 : [0, 0, 0, 0, 0, 0, 1, 1, 1, 1],
                                     6 : [0, 0, 0, 0, 0, 0, 0, 1, 1, 1],
                                     7 : [0, 0, 0, 0, 0, 0, 0, 0, 1, 1],
                                     8 : [0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
                                     9 : [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]}

    MULTIPLICATION_MATRIX = {0 : [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                             1 : [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
                             2 : [0, 2, 4, 6, 8, 0, 2, 4, 6, 8],
                             3 : [0, 3, 6, 9, 2, 5, 8, 1, 4, 7],
                             4 : [0, 4, 8, 2, 6, 0, 4, 8, 2, 6],
                             5 : [0, 5, 0, 5, 0, 5, 0, 5, 0, 5],
                             6 : [0, 6, 2, 8, 4, 0, 6, 2, 8, 4],
                             7 : [0, 7, 4, 1, 8, 5, 2, 9, 6, 3],
                             8 : [0, 8, 6, 4, 2, 0, 8, 6, 4, 2],
                             9 : [0, 9, 8, 7, 6, 5, 4, 3, 2, 1]}

    CARRY_FROM_MULTIPLICATION_MATRIX = {0 : [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                                        1 : [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                                        2 : [0, 0, 0, 0, 1, 1, 1, 1, 1, 1],
                                        3 : [0, 0, 0, 0, 1, 1, 1, 2, 2, 2],
                                        4 : [0, 0, 0, 1, 1, 2, 2, 2, 3, 3],
                                        5 : [0, 0, 1, 1, 2, 2, 3, 3, 4, 4],
                                        6 : [0, 0, 1, 1, 2, 3, 3, 4, 4, 5],
                                        7 : [0, 0, 1, 2, 2, 3, 4, 4, 5, 6],
                                        8 : [0, 0, 1, 2, 3, 4, 4, 5, 6, 7],
                                        9 : [0, 0, 1, 2, 3, 4, 5, 6, 7, 8]}

    # "Equal to" matrix
    EQ_MATRIX = {0 : [1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                 1 : [0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
                 2 : [0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
                 3 : [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
                 4 : [0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
                 5 : [0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
                 6 : [0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
                 7 : [0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
                 8 : [0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
                 9 : [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]}

    # "Greater than" matrix
    GT_MATRIX = {0 : [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                 1 : [1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                 2 : [1, 1, 0, 0, 0, 0, 0, 0, 0, 0],
                 3 : [1, 1, 1, 0, 0, 0, 0, 0, 0, 0],
                 4 : [1, 1, 1, 1, 0, 0, 0, 0, 0, 0],
                 5 : [1, 1, 1, 1, 1, 0, 0, 0, 0, 0],
                 6 : [1, 1, 1, 1, 1, 1, 0, 0, 0, 0],
                 7 : [1, 1, 1, 1, 1, 1, 1, 0, 0, 0],
                 8 : [1, 1, 1, 1, 1, 1, 1, 1, 0, 0],
                 9 : [1, 1, 1, 1, 1, 1, 1, 1, 1, 0]}

    # Constructor
    def __init__(self, digit, carry=0):
        digit = int(digit)
        if digit not in self.VALID_DIGITS:
            print(f"Invalid integer digit.")
        self.digit = digit
        self.carry = carry

    # Print() and string representation
    def __repr__(self):
        return f"{self.digit}"

    # String representation
    def __str__(self):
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

    # Closed
    # Commutative
    def __add__(self, rhs):
        sum = self.ADDITION_MATRIX[self.digit][rhs.digit]
        carry = self.CARRY_FROM_ADDITION_MATRIX[self.digit][rhs.digit]
        return IntegerDigit(sum, carry)
    def __sub__(self, rhs):
        diff = self.SUBTRACTION_MATRIX[self.digit][rhs.digit]
        return IntegerDigit(diff)
    def __mul__(self, rhs):
        prod = self.MULTIPLICATION_MATRIX[self.digit][rhs.digit]
        carry = self.CARRY_FROM_MULTIPLICATION_MATRIX[self.digit][rhs.digit]
        return IntegerDigit(prod)

    # Returns the "carry" (remainder) from addition
    def __mod__(self, rhs):
        carry = self.CARRY_FROM_ADDITION_MATRIX[self.digit][rhs.digit]
        return IntegerDigit(carry)

class Integer:
    """Base 10 Integer Class."""

    # Constructor
    def __init__(self, digits):
        self.digits = [IntegerDigit(digit) for digit in str(digits)]

    # Print() and string representation
    def __repr__(self):
        repr = ""
        for digit in self.digits:
            repr += str(digit)
        return f"{repr}"

    # Commutative
    def __add__(self, rhs):
        pass

def main():
    x = IntegerDigit(9)
    y = IntegerDigit(5)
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
    z = x + y
    print(f"{z}")
    z = x % y
    print(f"{z}")
    z = x * y
    print(f"{z}")
    w = Integer(123456789)
    print(w)

if __name__ == "__main__":
    main()