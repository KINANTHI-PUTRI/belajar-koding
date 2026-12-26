def celsius_ke(nilai, tujuan):
    if tujuan == "F":
        return nilai * 9 / 5 + 32
    if tujuan == "K":
        return nilai + 273.15
    if tujuan == "R":
        return nilai * 4 / 5
    raise ValueError("Tujuan harus F, K, atau R")


def main():
    try:
        celsius = float(input("Suhu dalam Celsius: "))
        tujuan = input("Ubah ke (F/K/R): ").strip().upper()
        hasil = celsius_ke(celsius, tujuan)
    except ValueError as salah:
        print(f"Input tidak valid: {salah}")
        return
    satuan = "K" if tujuan == "K" else f"°{tujuan}"
    print(f"{celsius:.1f}°C = {hasil:.2f} {satuan}")


if __name__ == "__main__":
    main()
