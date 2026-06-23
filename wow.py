import random
import string

target = "hello world"
genes = string.ascii_lowercase + " "

def random_string(length):
    return ''.join(random.choice(genes) for _ in range(length))

def fitness(s):
    return sum(1 for a, b in zip(s, target) if a == b)

def mutate(s):
    s = list(s)
    i = random.randint(0, len(s)-1)
    s[i] = random.choice(genes)
    return ''.join(s)

# شروع تصادفی
current = random_string(len(target))

generation = 0

while current != target:
    generation += 1

    # تولید نسخه جدید
    candidate = mutate(current)

    # اگر بهتر بود نگهش دار
    if fitness(candidate) >= fitness(current):
        current = candidate

    print(f"{generation}: {current}")

print("DONE:", current)



