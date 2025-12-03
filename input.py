# Fungsi untuk Memvalidasikan ISBN Dengan Digit 10
def validate_isbn10(isbn):
    isbn = isbn. replace('-','').replace(' ', '')
    if len(isbn) != 10:
        return False

    total = 0
    for i in range(9):
        if not isbn[i]. isdigit():
            return False
        total += (10 - i) * int(isbn[i])

# Digit terakhir bisa berupa angka atau 'x'
    if isbn[9].upper() == 'x':
        total += 10
    elif isbn[9].isdigit():
        total += int(isbn[9])
    else:
        return False
    
    return total % 11 == 0

# Fungsi untuk Memvalidasikan ISBN Dengan Digit 13
def validate_isbn13(isbn):
    isbn = isbn.replace('-', '').replace(' ','')
    if len(isbn) != 13:
        return False
    
    total = 0
    for i in range(12):
        if not isbn[i].isdigit():
            return False
        multiplier = 1 if i % 2 == 0 else 3
        total += multiplier * int(isbn[i])

    check_digit = (10 - (total % 10)) % 10
    return check_digit == int(isbn[12])