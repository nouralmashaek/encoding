import base64

def encode_hex(hex_str):
    # Clean up the input string (remove spaces or '0x' prefixes)
    hex_str = hex_str.strip().replace("0x", "").replace(" ", "")
    
    try:
        # Convert hex to an integer :))
        val = int(hex_str, 16)
    except ValueError:
        print("\n❌ Invalid hex number. Please make sure it only contains 0-9 and A-F.")
        return

    # Convert the integer to bytes (required for base32, 64, 85,, :)
    byte_length = (val.bit_length() + 7) // 8
    bytes_data = val.to_bytes(max(1, byte_length), byteorder='big')

    # 1. Binary
    binary_str = bin(val)[2:]
    
    # 2. Base32
    b32_str = base64.b32encode(bytes_data).decode('utf-8')
    
    # 3. Base64
    b64_str = base64.b64encode(bytes_data).decode('utf-8')
    
    # 4. Base128 (Computed mathematically as 7-bit chunk values which is weird :0
    temp_val = val
    b128_digits = []
    if temp_val == 0:
        b128_digits = [0]
    while temp_val > 0:
        b128_digits.append(temp_val % 128)
        temp_val //= 128
    b128_str = " ".join(map(str, b128_digits[::-1]))

    # 5. Base85
    b85_str = base64.b85encode(bytes_data).decode('utf-8')
    
    # 6. Ascii85
    a85_str = base64.a85encode(bytes_data).decode('utf-8')

    # Print the aligned results
    print("\n" + "="*50)
    print(f"  ENCODING RESULTS FOR: 0x{hex_str.upper()}")
    print("="*50)
    print(f"Binary:   {binary_str}")
    print(f"Base32:   {b32_str}")
    print(f"Base64:   {b64_str}")
    print(f"Base128:  {b128_str}  <- (as base-128 numeric components)")
    print(f"Base85:   {b85_str}")
    print(f"Ascii85:  {a85_str}")
    print("="*50)

if __name__ == "__main__":
    # This prompts for input AFTER you start the program :=)
    user_input = input("Enter a hex number (e.g., 48656c6c6f or 1A3F): ")
    encode_hex(user_input)
