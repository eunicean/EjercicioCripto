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
    binario = ""
    for n in asciiList:
        binario += numberToBinary(n)
    return binario

asc = [10,27]
print(asciiToBinary(asc))