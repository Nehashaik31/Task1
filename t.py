
def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)

def print_fibonacci_recursive(nterms):
    if nterms <= 0:
        print("Please enter a positive integer")
    else:
        for i in range(nterms):
            print(fib_recursive(i), end=" ")
        print()

def print_fibonacci_iterative(nterms):
    if nterms <= 0:
        print("Please enter a positive integer")
    elif nterms == 1:
        print(0)
    else:
        n1, n2 = 0, 1
        count = 0
        while count < nterms:
            print(n1, end=" ")
            n1, n2 = n2, n1 + n2
            count += 1
        print()

if __name__=="__main__": 
    n = int(input("Enter number of terms: "))
    print("\nRecursive version:")
    print_fibonacci_recursive(n)
    print("Iterative version:")
    print_fibonacci_iterative(n)