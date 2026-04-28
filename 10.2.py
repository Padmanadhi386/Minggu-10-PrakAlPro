def soal(filename):
    print("nama file:", filename)
    handle = open(filename, "r")
    for baris in handle:
        bagian = baris.strip().split("||")
        soal = bagian[0].strip()
        kunci = bagian[1].strip()
        print(soal)
        jawab = input("Jawab: ")

        if jawab.strip().lower() == kunci.lower():
            print("Jawaban benar!")
        else:
            print("Jawaban salah!")
    handle.close()
        
soal("soal.txt")