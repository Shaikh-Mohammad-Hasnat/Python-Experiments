str="hasnat"

def get_ascii_num(str):
    list_ascii=[]
    for char in str:
        list_ascii.append(ord(char))
    return list_ascii

def convert_to_binary(ascii_list):
    list_binary=[]
    for num in ascii_list:
        list_binary.append(bin(num).replace("0b",""))
    return list_binary

def eight_bit_binary(binary_list):
    eight_bit_list = []
    for binary in binary_list:
        eight_bit = binary.zfill(8)
        eight_bit_list.append(eight_bit)
    return eight_bit_list

def binary_to_ascii(eight_bit_list):
    ascii_chars = []
    for binary in eight_bit_list:
        ascii_chars.append(chr(int(binary, 2)))
    return ''.join(ascii_chars)

print(str)
print(get_ascii_num(str))
print(convert_to_binary(get_ascii_num(str)))
print(eight_bit_binary(convert_to_binary(get_ascii_num(str))))
print(binary_to_ascii(eight_bit_binary(convert_to_binary(get_ascii_num(str)))))

