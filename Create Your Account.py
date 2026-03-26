# Simulasi Pembuatan Akun
import datetime as dt
import pandas as pd

dn = []
dtl = []
du = []
ds = []
dh = []
dp = []


print(" Selamat Datang di Laman Pembuatan Akun ".center(80,"="))
print("Harap diperhatikan bahwa Anda harus memasukkan nama asli Anda! Bukan nama samaran.")
nama = input("Silakan Masukkan Nama Anda \t\t: ")
tahun = int(input("Silakan masukkan tahun lahir Anda \t: "))
bulan = int(input("Silakan masukkan bulan lahir Anda \t: "))
tanggal = int(input("Silakan masukkan tanggal lahir Anda \t: "))

hari_ini = dt.date.today()
ttl = dt.date(tahun, bulan, tanggal)
usia = ((hari_ini - ttl)/365).days
if usia >= 18:
        surel = input("Silakan Masukkan e-mail Anda \t: ")
        hp = input("Silakan Masukkan Nomor Handphone Anda \t: ")

        print("""
        Silakan buat password!
        Ketentuan harus mengandung huruf kapital dan kapitil serta campuran dengan angka!
        """)
        pw = input("Silakan Buat Password Anda \t: ")
        pw3 = pw.isalnum()

        if pw3 == True:
            recheck = input("Silakan masukkan kembali password Anda \t: ")
            if recheck == pw:
                print("Selamat, akun Anda berhasil dibuat")
            else:
                print("Password tidak sesuai")
                recheck = input("Silakan masukkan kembali password Anda \t: ")
                

                dn.append(nama)
                dtl.append(ttl)
                du.append(usia)
                ds.append(surel)
                dh.append(hp)
                dp.append(pw)

                data_akun = {
                        'Nama' : dn,
                        'Tanggal Lahir' : dtl,
                        'Usia' : du,
                        'E-mail' : ds,
                        'Nomor Handphone' : dh,
                        'Password' : pw
                }
                data = pd.DataFrame(data_akun)
                data.index = range(1, len(data)+1)
                print(f"\n\n{data}")
else:
     print(f"Usia Anda tidak memenuhi syarat. \nSilakan coba {18-usia} tahun lagi! \nBELAJAR YANG BENER DECK😉")