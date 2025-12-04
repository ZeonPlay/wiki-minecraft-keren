class Resep:
    def __init__(self, nama, alat, bahan, langkah):
        self.nama = nama
        self.alat = alat
        self.bahan = bahan
        self.langkah = langkah
    
    def tampilkan_resep(self):
        print("\n" + "="*50)
        print(f"RESEP {self.nama.upper()}")
        print("="*50)
        
        print("\nALAT YANG DIBUTUHKAN:")
        for i, alat in enumerate(self.alat, 1):
            print(f"   {i}. {alat}")
        
        print("\nBAHAN-BAHAN:")
        for i, bahan in enumerate(self.bahan, 1):
            print(f"   {i}. {bahan}")
        
        print("\nCARA MEMASAK:")
        for i, langkah in enumerate(self.langkah, 1):
            print(f"   {i}. {langkah}")
        
        print("\n" + "="*50)


class ManajemenResep:
    
    def __init__(self):
        self.daftar_resep = {}
        self.inisialisasi_resep()
    
    def inisialisasi_resep(self):
        
        # Resep Mie Goreng
        mie_goreng = Resep(
            nama="Mie Goreng",
            alat=[
                "Wajan",
                "Spatula",
                "Piring",
                "Pisau",
                "Telenan"
            ],
            bahan=[
                "1 bungkus mie telur",
                "2 siung bawang putih (cincang)",
                "3 siung bawang merah (iris)",
                "1 butir telur",
                "2 sdm kecap manis",
                "1 sdm kecap asin",
                "Sayuran (sawi/kol)",
                "Garam dan merica secukupnya",
                "Minyak goreng"
            ],
            langkah=[
                "Rebus mie hingga setengah matang, tiriskan",
                "Panaskan minyak, tumis bawang putih dan bawang merah hingga harum",
                "Masukkan telur, orak-arik hingga matang",
                "Tambahkan sayuran, aduk sebentar",
                "Masukkan mie, kecap manis, kecap asin, garam, dan merica",
                "Aduk rata hingga bumbu meresap dan mie matang",
                "Angkat dan sajikan selagi hangat"
            ]
        )
        
        # Resep Nasi Goreng
        nasi_goreng = Resep(
            nama="Nasi Goreng",
            alat=[
                "Wajan",
                "Spatula",
                "Piring",
                "Pisau",
                "Telenan",
                "Cobek/blender"
            ],
            bahan=[
                "2 piring nasi putih",
                "3 siung bawang putih",
                "5 siung bawang merah",
                "2 butir telur",
                "2 sdm kecap manis",
                "Cabai rawit sesuai selera",
                "Daun bawang",
                "Garam dan penyedap secukupnya",
                "Minyak goreng"
            ],
            langkah=[
                "Haluskan bawang merah, bawang putih, dan cabai",
                "Panaskan minyak, tumis bumbu halus hingga harum",
                "Masukkan telur, orak-arik hingga setengah matang",
                "Masukkan nasi putih, aduk rata",
                "Tambahkan kecap manis, garam, dan penyedap",
                "Aduk terus hingga bumbu meresap sempurna",
                "Masukkan daun bawang, aduk sebentar",
                "Angkat dan sajikan dengan pelengkap"
            ]
        )
        
        # Resep Ayam Goreng
        ayam_goreng = Resep(
            nama="Ayam Goreng",
            alat=[
                "Wajan/penggorengan",
                "Piring",
                "Pisau",
                "Mangkuk untuk bumbu",
                "Sendok"
            ],
            bahan=[
                "500 gram ayam (potong sesuai selera)",
                "5 siung bawang putih (haluskan)",
                "3 cm kunyit (haluskan)",
                "2 cm jahe (haluskan)",
                "1 sdt ketumbar bubuk",
                "Garam secukupnya",
                "Air secukupnya",
                "Minyak untuk menggoreng"
            ],
            langkah=[
                "Haluskan bawang putih, kunyit, dan jahe",
                "Campurkan bumbu halus dengan ketumbar, garam, dan sedikit air",
                "Lumuri ayam dengan bumbu, diamkan 30 menit",
                "Rebus ayam dengan bumbu hingga bumbu meresap dan air menyusut",
                "Tiriskan ayam",
                "Panaskan minyak dengan api sedang",
                "Goreng ayam hingga kecoklatan dan matang",
                "Tiriskan dan sajikan selagi hangat"
            ]
        )
        
        # Simpan resep ke dalam dictionary
        self.daftar_resep["1"] = mie_goreng
        self.daftar_resep["2"] = nasi_goreng
        self.daftar_resep["3"] = ayam_goreng
    
    def tampilkan_menu(self):
        print("\n" + "="*50)
        print("SISTEM MANAJEMEN RESEP MAKANAN")
        print("="*50)
        print("\nSilakan pilih resep yang ingin Anda lihat:")
        print("1. Mie Goreng")
        print("2. Nasi Goreng")
        print("3. Ayam Goreng")
        print("\nKetik 'keluar' untuk mengakhiri program")
        print("="*50)
    
    def dapatkan_resep(self, pilihan):
        return self.daftar_resep.get(pilihan)


def jalankan_program():
    sistem = ManajemenResep()
    
    while True:
        sistem.tampilkan_menu()
        pilihan = input("\nMasukkan pilihan Anda: ").strip().lower()
        
        if pilihan == "keluar":
            print("\nTerima kasih telah menggunakan sistem resep!")
            print("Selamat memasak!\n")
            break
        
        if pilihan in ["1", "2", "3"]:
            resep = sistem.dapatkan_resep(pilihan)
            resep.tampilkan_resep()
            
            input("\nTekan Enter untuk kembali ke menu...")
        else:
            print("\nPilihan tidak valid! Silakan pilih 1, 2, 3, atau ketik 'keluar'")
            input("Tekan Enter untuk melanjutkan...")


# Menjalankan program
if __name__ == "__main__":
    jalankan_program()