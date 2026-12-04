# Part I - Fibonacci Sequence

def fibonnaci(n):
    if n < 0:
        raise ValueError("Number must be non-negative")
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonnaci(n - 1) + fibonnaci(n - 2)
# Part II - Euclid's GCD Algorithm

def gcd(a, b):
    if b == 0:
        return abs(a)
    return gcd(b, a % b)
# Part III - String Comparison

def compareTo(s1, s2):
    if s1 == "" and s2 == "":
        return 0

    if s1 == "":
        return -1

    if s2 == "":
        return 1

    if s1[0] < s2[0]:
        return -1

    if s1[0] > s2[0]:
        return 1

    return compareTo(s1[1:], s2[1:])
# Testing the recursive functions

if __name__ == "__main__":

    print("Part I - Fibonacci Sequence")
    print(fibonnaci(0))
    print(fibonnaci(1))
    print(fibonnaci(5))
    print(fibonnaci(10))

    print("\nPart II - GCD Algorithm")
    print(gcd(48, 18))
    print(gcd(20, 10))
    print(gcd(17, 13))

    print("\nPart III - String Comparison")
    print(compareTo("apple", "banana"))
    print(compareTo("apple", "apple"))
    print(compareTo("banana", "apple"))
    print(compareTo("cat", "car"))
    print(compareTo("cat", "cats"))