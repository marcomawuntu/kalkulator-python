def kali (a, b):
    """Mengembalikan hasil a * b."""
    return a * b 

def bagi (a, b):
    """Mengembalikan hasil a / b.
    Error jika b = 0"""
    if b == 0:
        raise ValueError("Tidak bisa membagi dengan nol")
    return a / b   