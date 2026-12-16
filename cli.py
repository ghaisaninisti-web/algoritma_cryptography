from cipher import decrypt, encrypt, normalize_text


def main() -> None:
    print("=== Ghaisani Shift-Tag Cipher (CLI) ===")
    print("1. Enkripsi (Plaintext -> Ciphertext)")
    print("2. Dekripsi (Ciphertext -> Plaintext)")
    mode = input("Pilih mode (1/2): ").strip()
    key = int(input("Masukkan key angka (default 3): ").strip() or "3")

    if mode == "1":
        teks = input("Masukkan plaintext: ")
        print("Normalisasi:", normalize_text(teks))
        print("Ciphertext :", encrypt(teks, key))
    elif mode == "2":
        cipher = input("Masukkan ciphertext (contoh 23G-08H-22A): ")
        print("Plaintext  :", decrypt(cipher, key))
    else:
        print("Pilihan tidak valid.")


if __name__ == "__main__":
    main()