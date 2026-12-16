import re

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
NAME_KEY = re.sub(r"[^A-Z]", "", "GHAISANI INTERNISTI".upper())


def normalize_text(text: str) -> str:
    return re.sub(r"[^A-Z]", "", text.upper())


def encrypt(plaintext: str, key: int = 3, name_key: str = NAME_KEY) -> str:
    clean = normalize_text(plaintext)
    clean_name = re.sub(r"[^A-Z]", "", name_key.upper())
    if not clean or not clean_name:
        return ""

    shift = key % 26
    tokens = []

    for i, ch in enumerate(clean):
        idx = ALPHABET.index(ch)
        num = ((idx + shift) % 26) + 1
        tag = clean_name[i % len(clean_name)]
        tokens.append(f"{num:02d}{tag}")

    return "".join(tokens)


def decrypt(ciphertext: str, key: int = 3) -> str:
    shift = key % 26
    cleaned = re.sub(r"[^A-Z0-9]", "", ciphertext.upper())
    if not cleaned:
        return ""

    pairs = re.findall(r"(\d{2})([A-Z])", cleaned)
    if not pairs:
        return "?"

    result = []
    for num_str, _ in pairs:
        num = int(num_str)
        old_idx = (num - 1 - shift) % 26
        result.append(ALPHABET[old_idx])

    return "".join(result)