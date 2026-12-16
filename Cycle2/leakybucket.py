cap = int(input("Enter bucket size: "))
process = int(input("Enter processing rate: "))
nsec = int(input("Enter number of seconds: "))

inp = []
count = 0

for i in range(nsec):
    inp.append(int(input(f"Packet at second {i+1}: ")))

print("Second\tReceived\tSent\tLeft\tDropped")

for i in range(nsec):
    count += inp[i]

    drop = max(0, count - cap)
    count = min(count, cap)

    sent = min(count, process)
    count -= sent

    print(f"{i+1}\t{inp[i]}\t\t{sent}\t{count}\t{drop}")

i = nsec

while count > 0:
    sent = min(count, process)
    count -= sent
    i += 1

    print(f"{i}\t0\t\t{sent}\t{count}\t0")