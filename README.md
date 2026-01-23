# EjercicioCripto
Ejercicios de Criptografía

- ASCII a Binario
``` python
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
```
- Base64 a Binario
```python
def base64_a_binario(texto):
    resultado = ""
    for c in texto:
        indice = BASE64.index(c)
        binario = ""
        while indice > 0:
            binario = str(indice % 2) + binario
            indice //= 2
        binario = binario.zfill(6)
        resultado += binario
    return resultado
```
- Binario a Base64
- Binario a ASCII
``` python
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
```

- Base64 a ASCII (Binario de por medio)
- XOR a Binario