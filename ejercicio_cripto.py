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
def base64ToAscii(base64Text):
    binario = ''.join(base64ToBinary(base64Text))
    res = []
    for n in range(0, len(binario), 8):
        bloque = binario[n:n+8]
        if len(bloque) == 8:
            res.append(bloque)
    return binaryToAscii(res)

# XOR a Binario
def xorBinario(bin1, bin2):
    resultado = ""
    for b1, b2 in zip(bin1, bin2):
        resultado += '0' if b1 == b2 else '1'
    return resultado


asc = [65,66]
res_ascciToBinary = asciiToBinary(asc)
print(f"ASCII A BINARIO : {res_ascciToBinary}")
print(f"BINARIO A ASCII : {binaryToAscii(res_ascciToBinary)}")

base64Test="Casa"
print(f"BASE64 A BINARIO: {base64ToBinary(base64Test)}")
print(f"BINARIO A BASE64: {binaryToBase64(base64ToBinary(base64Test))}")

base64message = "UHVyZSBWYW5pbGxhIENvb2tpZQ"
print(f"BASE64 A ASCII  : {base64ToAscii(base64message)}")
text_string = "".join([chr(value) for value in base64ToAscii(base64message)])
print("- Mensaje esperado: Pure Vanilla Cookie")
print(f"- Mensaje obtenido: {text_string}")

print(f"APLICANDO XOR A BINARIOS: {xorBinario("10101010", "11001100")}")