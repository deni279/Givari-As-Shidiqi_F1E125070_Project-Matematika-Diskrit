# Codingan utara
from input import validate_isbn10, validate_isbn13


if __name__ == "__main__":
    print("Hallo Programmer Selamat Datang di Validasi ISBN 10 atau 13 Digit")
    print("By Givari As Shidiqi")

    isbn = input("Silahkan Masukkan Digit ISBN mu: ")

    if len(isbn.replace('-', '').replace(' ', '')) == 10:
        if validate_isbn10(isbn):
            print("ISBN 10 Digit valid.")
        else:
            print("ISBN tidak valid.")

    elif len(isbn.replace('-', '').replace(' ', '')) == 13:
        if validate_isbn13(isbn):
            print("ISBN 13 Digit valid.")
        else:
            print("ISBN tidak valid.")

    else:
        print("Jumlah Digit ISBN Mu Tidak Valid, Pastikan Jumlah Digit ISBNMu 10 Atau 13.")