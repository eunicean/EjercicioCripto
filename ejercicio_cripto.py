# ascii a binario
def asciiToBinary(asciiList):
    binario = []
    for nums in asciiList:
        if nums == 0:
            return "0"
        bin = ""
        while nums > 0:
            remainder = nums % 2
            bin = str(remainder) + bin
            nums = nums // 2
        binario.append(bin)
    return binario

# binary to ascii
def binaryToAscii(binaryList):
    asciiResultado = []

    for n in binaryList:
        num_binario = n[::-1]
        decimal = 0

        for pos in range(len(num_binario)):
            decimal += int(num_binario[pos]) * (2**pos)
        
        asciiResultado.append(decimal)
    return asciiResultado

# Base64 a Binario
BASE64 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"

def base64ToBinary(text):
    resultado = []
    for c in text:
        indice = BASE64.index(c)
        binario = ""
        while indice > 0:
            binario = str(indice % 2) + binario
            indice //= 2
        resultado.append(binario.zfill(6))
    return resultado

# Binario a base 64
def binaryToBase64(binaryList):
    base64Res = ""

    for n in binaryList:
        num_binario = n[::-1]
        decimal = 0

        for pos in range(len(num_binario)):
            decimal += int(num_binario[pos]) * (2**pos)
        
        base64Res += BASE64[decimal]
    return base64Res

# Base64 a ASCII
def base64ToAscii():
    return

# XOR a Binario
def xorToBinario():
    return


asc = [65,66]
res_ascciToBinary = asciiToBinary(asc)
print(f"ASCII A BINARIO : {res_ascciToBinary}")
print(f"BINARIO A ASCII: {binaryToAscii(res_ascciToBinary)}")

base64Test="Casa"
print(f"BASE64 A BINARIO: {base64ToBinary(base64Test)}")
print(f"BINARIO A BASE64: {binaryToBase64(base64ToBinary(base64Test))}")