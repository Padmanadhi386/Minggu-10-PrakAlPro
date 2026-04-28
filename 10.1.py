def bandingkanFile(file1, file2):
    f1 = open(file1, "r")
    f2 = open(file2, "r")
    baris1 = f1.readlines()
    baris2 = f2.readlines()
    max_len = max(len(baris1), len(baris2))

    for i in range(max_len):
        if i < len(baris1):
            b1 = baris1[i].strip()
        else:
            b1 = "-tidak ada-"
        if i < len(baris2):
            b2 = baris2[i].strip()
        else:
            b2 = "-tidak ada-"
        if b1 != b2:
            print(f"Baris ke-{i+1}")
            print("File1:", b1)
            print("File2:", b2)
            print()
    f1.close()
    f2.close()

bandingkanFile("file1.txt", "file2.txt")