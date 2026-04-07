def cek_safe_state():
    proses = 4
    resource = 3

    allocation = [
        [1, 0, 1],
        [2, 1, 0],
        [3, 1, 1],
        [0, 0, 2]
    ]

    maximum = [
        [3, 2, 2],
        [6, 1, 3],
        [3, 1, 4],
        [4, 2, 2]
    ]

    available = [2, 1, 1]

    need = []
    for i in range(proses):
        row = []
        for j in range(resource):
            row.append(maximum[i][j] - allocation[i][j])
        need.append(row)

    selesai = [False] * proses
    urutan_aman = []

    print("\n=== PROSES CEK SAFE STATE ===")

    while len(urutan_aman) < proses:
        ditemukan = False

        for i in range(proses):
            if not selesai[i]:
                bisa_jalan = True

                for j in range(resource):
                    if need[i][j] > available[j]:
                        bisa_jalan = False
                        break

                if bisa_jalan:
                    print(f"\nProses P{i} dijalankan")
                    print(f"Kebutuhan: {need[i]}")
                    print(f"Resource sebelum: {available}")

                    for j in range(resource):
                        available[j] += allocation[i][j]

                    print(f"Resource sesudah: {available}")

                    urutan_aman.append(i)
                    selesai[i] = True
                    ditemukan = True

        if not ditemukan:
            print("\nSistem TIDAK SAFE")
            return

    print("\nSISTEM SAFE")
    print("Urutan:", " -> ".join([f"P{i}" for i in urutan_aman]))


cek_safe_state()