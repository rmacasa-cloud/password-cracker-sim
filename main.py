import argparse, itertools, string, time, hashlib, sys

def brute_force(target: str, max_len: int = 4, charset: str = string.ascii_lowercase):
    start = time.time()
    attempts = 0
    for length in range(1, max_len + 1):
        for combo in itertools.product(charset, repeat=length):
            attempts += 1
            guess = ''.join(combo)
            if guess == target:
                dt = time.time() - start
                return True, guess, attempts, dt
    return False, None, attempts, time.time() - start

def wordlist_check(target: str, words=None):
    if words is None:
        words = [
            "123456", "password", "123456789", "qwerty", "abc123",
            "password1", "iloveyou", "admin", "welcome", "monkey"
        ]
    start = time.time()
    for i, w in enumerate(words, 1):
        if w == target:
            return True, w, i, time.time() - start
    return False, None, len(words), time.time() - start

def hash_demo(target: str):
    digest = hashlib.sha256(target.encode()).hexdigest()
    print(f"SHA-256('{target}') = {digest}")
    print("Note: Hashes are one-way; you don't 'decrypt' them—you crack by guessing.")

def main():
    ap = argparse.ArgumentParser(description="Educational password cracking simulation.")
    ap.add_argument("--mode", choices=["brute", "wordlist", "hash"], required=True)
    ap.add_argument("--target", required=True, help="Target password or string")
    ap.add_argument("--max-len", type=int, default=4, help="Max length for brute force")
    ap.add_argument("--charset", default="lower", help="lower|alnum|hex|custom")
    ap.add_argument("--custom", default="", help="Custom charset when --charset=custom")
    args = ap.parse_args()

    if args.charset == "lower":
        charset = string.ascii_lowercase
    elif args.charset == "alnum":
        charset = string.ascii_letters + string.digits
    elif args.charset == "hex":
        charset = string.hexdigits.lower().replace('x', '')
    elif args.charset == "custom":
        charset = args.custom
    else:
        print("Unknown charset; defaulting to lowercase")
        charset = string.ascii_lowercase

    if args.mode == "hash":
        hash_demo(args.target)
        return

    if args.mode == "wordlist":
        ok, guess, attempts, dt = wordlist_check(args.target)
    else:
        ok, guess, attempts, dt = brute_force(args.target, args.max_len, charset)

    print(f"Success: {ok}")
    print(f"Guess: {guess}")
    print(f"Attempts: {attempts}")
    print(f"Time: {dt:.4f}s")

if __name__ == "__main__":
    sys.exit(main())
