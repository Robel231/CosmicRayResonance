import random
import sys

def generate():
    if len(sys.argv) > 1:
        random.seed(sys.argv[1])
        
    N = random.randint(1, 100) # Small default for testing
    if len(sys.argv) > 2:
        N = int(sys.argv[2])
        
    print(N)
    A = [random.randint(1, 1000) for _ in range(N)]
    print(*(A))

if __name__ == "__main__":
    generate()
