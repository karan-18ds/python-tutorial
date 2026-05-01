#Using While Loop

pos = -1

def search(list, n):
    l = 0
    u = len(list) - 1

    while l <= u:
        mid = (l + u) // 2    # FIXED: use l, not 1

        if list[mid] == n:
            globals()['pos'] = mid
            return True
        else:
            if list[mid] < n:
                l = mid + 1
            else:
                u = mid - 1

    return False   # FIXED: must be inside function


list = [4,5,7,8,12,45,99,102]
n = 45

if search(list, n):
    print("Found at", pos + 1)
else:
    print("Not Found")
