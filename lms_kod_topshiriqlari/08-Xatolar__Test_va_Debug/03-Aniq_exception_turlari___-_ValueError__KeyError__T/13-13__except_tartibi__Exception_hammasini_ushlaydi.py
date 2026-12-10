try:
    n = int(input())
except ValueError:
    print("ERR")
except Exception:
    print("ERR")
else:
    print(n)
    