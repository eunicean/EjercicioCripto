import base64

# ascii a binario
def numberToBinary (nums): 
    if nums == 0:
        return "0"
    binario = ""
    while nums > 0:
        remainder = nums % 2
        binario = str(remainder) + binario
        nums = nums // 2
    return binario

def asciiToBinary(asciiList):
    binario = []
    for n in asciiList:
        binario.append(numberToBinary(n))
    return binario

# binary to ascii
def binaryToNumber(number):
    num_binario = number[::-1]
    decimal = 0

    for pos in range(len(num_binario)):
        decimal += int(num_binario[pos]) * (2**pos)
    
    return decimal

def binaryToAscii(binaryList):
    asciiResultado = []

    for n in binaryList:
        asciiResultado.append(binaryToNumber(n))
    return asciiResultado



asc = [65,66]
res_ascciToBinary = asciiToBinary(asc)
print(res_ascciToBinary)
print(binaryToAscii(res_ascciToBinary))
