import re

class Integer:
    """Base 10 Integer Class."""
    def __init__(self, int_string):
        valid_integer_re = re.compile(r"\d\d*")
        int_string = int_string.lstrip("0")
        if not valid_integer_re.fullmatch(int_string):
            print(f"Invalid integer.")
        else:
            print(int_string)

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
    Integer("012345")
    Integer("test")
    Integer("a123")
    Integer("0")

if __name__ == "__main__":
    main()