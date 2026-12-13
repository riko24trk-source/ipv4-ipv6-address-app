# Fitur pemeriksaan dan validasi alamat IPv4 dan IPv6
import ipaddress

print("=== APLIKASI PEMERIKSA ALAMAT IP ===")

ip = input("Masukkan alamat IP: ")

try:
    alamat = ipaddress.ip_address(ip)

    print("Alamat IP valid")

    if alamat.version == 4:
        print("Jenis IP: IPv4")
    else:
        print("Jenis IP: IPv6")

except ValueError:
    print("Alamat IP tidak valid")
