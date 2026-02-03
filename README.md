# Ejercicios de Criptografía

## Parte 1
[Investigación de cifrado](Investigacion.pdf)

## Parte 2
![reference](conversion.png)

- ASCII a Binario
``` python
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
```
- Base64 a Binario
```python
def base64ToBinary(texto):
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
```python
def binaryToBase64(binaryList):
    base64Res = ""

    for n in binaryList:
        num_binario = n[::-1]
        decimal = 0

        for pos in range(len(num_binario)):
            decimal += int(num_binario[pos]) * (2**pos)
        
        base64Res += BASE64[decimal]
    return base64Res
```
- Binario a ASCII
``` python
def binaryToAscii(binaryList):
    asciiResultado = []

    for n in binaryList:
        num_binario = n[::-1]
        decimal = 0

        for pos in range(len(num_binario)):
            decimal += int(num_binario[pos]) * (2**pos)
        
        asciiResultado.append(decimal)
    return asciiResultado
```

- Base64 a ASCII (Binario de por medio)
```python
def base64ToAscii(base64Text):
    binario = ''.join(base64ToBinary(base64Text))
    res = []
    for n in range(0, len(binario), 8):
        bloque = binario[n:n+8]
        if len(bloque) == 8:
            res.append(bloque)
    return binaryToAscii(res)
```
- XOR a Binario
```python
def xorBinario(bin1, bin2):
    resultado = ""
    for b1, b2 in zip(bin1, bin2):
        resultado += '0' if b1 == b2 else '1'
    return resultado
```