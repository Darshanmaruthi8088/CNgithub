def crc_division(data, generator):

    data = list(data)

    for i in range(len(data) - len(generator) + 1):

        if data[i] == '1':

            for j in range(len(generator)):

                if data[i+j] == generator[j]:
                    data[i+j] = '0'
                else:
                    data[i+j] = '1'

    return ''.join(data)


generator = input("Enter generator polynomial: ")
message = input("Enter message: ")

n = len(generator) - 1

temp = message + '0' * n

print("Message appended with zeros:", temp)

result = crc_division(temp, generator)

checksum = result[-n:]

print("Checksum:", checksum)

transmitted = message + checksum

print("Transmitted message:", transmitted)

received = input("Enter received message: ")

result = crc_division(received, generator)

remainder = result[-n:]

if '1' in remainder:
    print("Received message contains error")
else:
    print("Received message is error-free")