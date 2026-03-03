import tkinter as tk #Graphical user interface

############################# Alphabet Mapping (Reverse order) #############################

last_freq_map = {} #Stored most recent substitution map

#Load .txt files
def log_action(action_type, input_text, result_text, freq=None, freq_map=None):
    with open("log.txt", "a") as f:
        f.write(f"\n*********** {action_type.upper()} ***********\n")
        f.write(f"Input: {input_text}\n")
        f.write(f"Output: {result_text}\n")

        if freq:
            f.write("\nLetter Frequency:\n")
            for char, count in freq.items():
                f.write(f"{char}: {count}\n")

        if freq_map:
            f.write("\nSubstitution Mapping:\n")
            for orig, sub in freq_map.items():
                f.write(f"{orig} -> {sub}\n")

#Creating reverse alphabet
def frequency_based_reverse_cipher(text):
    text = text.upper() #Convert to uppercase

    #Count letter frequency
    freq = {}
    for ch in text:
        if ch.isalpha():
            if ch in freq:
                freq[ch] += 1
            else:
                freq[ch] = 1

    # Sort letters by frequency (most frequent to least frequent)
    sorted_letters = [item[0] for item in sorted(freq.items(), key=lambda x: -x[1])]

    # Build reverse alphabet: Z → A
    reverse_alphabet = [chr(i) for i in range(ord('Z'), ord('A') - 1, -1)]

    # Map most frequent letters to first letters of reverse alphabet
    freq_map = {letter: reverse_alphabet[i] for i, letter in enumerate(sorted_letters)}

############################# Encryption #############################

    encrypted = ''
    for ch in text:
        if ch.isalpha():
            encrypted += freq_map[ch]
        else:
            encrypted += ch

    return encrypted, freq, freq_map


############################# DECRYPTION #############################

def decrypt_cipher(encrypted_text, freq_map):
    # Reverse the mapping: Z → A, Y → T, etc.
    reverse_map = {v: k for k, v in freq_map.items()}

    decrypted = ''
    for ch in encrypted_text:
        if ch.isalpha():
            decrypted += reverse_map.get(ch, '?') 
        else:
            decrypted += ch
    return decrypted



############################# CLEAR #############################

def on_clear():
    input_entry.delete(0, tk.END)
    decrypt_input_entry.delete(0, tk.END)
    result_var.set("")
    decrypt_var.set("")
    freq_label.config(text="")



############################# ENCRYPTION BUTTON FUNCTION #############################

def on_encrypt():
    global last_freq_map
    user_text = input_entry.get()
    encrypted, freq, freq_map = frequency_based_reverse_cipher(user_text)

    result_var.set(encrypted)
    last_freq_map = freq_map  # Store for decryption use

    # Show frequency table
    freq_text = '\n'.join([f"{char}: {count}" for char, count in freq.items()])
    freq_label.config(text=f"Frequencies:\n{freq_text}")

    # Clear old decrypt result
    decrypt_var.set("")

    # Log the encryption
    log_action("ENCRYPTION", user_text, encrypted, freq=freq, freq_map=freq_map)


############################# DECRYPTION BUTTON FUNCTION #############################

def on_decrypt():
    if not last_freq_map:
        decrypt_var.set("Please encrypt something first.")
        return

    user_encrypted = decrypt_input_entry.get().upper()
    decrypted = decrypt_cipher(user_encrypted, last_freq_map)
    decrypt_var.set(f"Decrypted Text: {decrypted}")

    # Count letter frequency of the encrypted input
    encrypted_freq = {}
    for ch in user_encrypted:
        if ch.isalpha():
            if ch in encrypted_freq:
                encrypted_freq[ch] += 1
            else:
                encrypted_freq[ch] = 1
                
    freq_text = '\n'.join([f"{char}: {count}" for char, count in encrypted_freq.items()])

    # Reuse the original encryption mapping
    mapping_text = '\n'.join([f"{k} -> {v}" for k, v in last_freq_map.items()])

    # Print to console
    print("\n*********** DECRYPTION ***********")
    print(f"Input: {user_encrypted}")
    print(f"Output: {decrypted}")
    print("\nLetter Frequency:")
    print(freq_text)
    print("\nSubstitution Mapping (from encryption):")
    print(mapping_text)

    # Log all
    with open("log.txt", "a") as f:
        f.write(f"\n*********** DECRYPTION ***********\n")
        f.write(f"Input: {user_encrypted}\n")
        f.write(f"Output: {decrypted}\n")
        f.write("\nLetter Frequency:\n")
        for char, count in encrypted_freq.items():
            f.write(f"{char}: {count}\n")
        f.write("\nSubstitution Mapping :\n")
        for k, v in last_freq_map.items():
            f.write(f"{k} -> {v}\n")



############################# GUI #############################

root = tk.Tk()
root.title("Reverse Frequency Cipher")
root.geometry("500x500")
root.configure(bg="#E6E6FA")  

font_label = ("Helvetica", 10, "bold")
font_output = ("Courier", 12)

tk.Label(root, text="Reverse Frequency Cipher Tool", font=("Helvetica", 16, "bold"), bg="#E6E6FA").pack(pady=10)

# Encrypt input
tk.Label(root, text="🔐 ENCRYPTION", font=("Helvetica", 12, "bold"), bg="#E6E6FA").pack(pady=(10, 0))
tk.Label(root, text="Enter text to encrypt:", bg="#E6E6FA", font=font_label).pack()
input_entry = tk.Entry(root, width=50)
input_entry.pack(pady=5)

# Encrypt button
tk.Button(root, text="Encrypt", command=on_encrypt, bg="#F558A6", fg="white", padx=10).pack(pady=10)

# Encrypted output
tk.Label(root, text="Encrypted Text:", bg="#E6E6FA", font=font_label).pack()
result_var = tk.StringVar()
tk.Label(root, textvariable=result_var, font=("Courier", 14), bg="#E6E6FA").pack()

# Frequency output
freq_label = tk.Label(root, text="", justify="left", bg="#E6E6FA", font=font_output)
freq_label.pack(pady=10)

# Decrypt input
tk.Label(root, text="🔓 DECRYPTION", font=("Helvetica", 12, "bold"), bg="#E6E6FA").pack(pady=(10, 0))
tk.Label(root, text="Enter encrypted text to decrypt:", bg="#E6E6FA", font=font_label).pack()
decrypt_input_entry = tk.Entry(root, width=50)
decrypt_input_entry.pack(pady=5)

# Decrypt button
tk.Button(root, text="Decrypt", command=on_decrypt, bg="#F558A6", fg="white", padx=10).pack(pady=(5, 2))

# Clear button
tk.Button(root, text="Clear", command=on_clear, bg="#f44336", fg="white", padx=10).pack(pady=(0, 10))

# Decrypted output
decrypt_var = tk.StringVar()
tk.Label(root, textvariable=decrypt_var, font=font_output, bg="#E6E6FA").pack(pady=5)

root.mainloop()
