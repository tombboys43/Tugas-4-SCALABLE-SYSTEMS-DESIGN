import requests

while True:

    print()
    print("1. Lihat Data Node A")
    print("2. Lihat Data Node B")
    print("3. Lihat Data Node C")
    print("4. Update Saldo")
    print("5. Keluar")

    pilih=input("Pilih : ")

    if pilih=="1":
        print(requests.get("http://localhost:5000/read").json())

    elif pilih=="2":
        print(requests.get("http://localhost:5001/read").json())

    elif pilih=="3":
        print(requests.get("http://localhost:5002/read").json())

    elif pilih=="4":

        saldo=int(input("Saldo baru : "))

        print(requests.post(
            "http://localhost:5000/write",
            json={"saldo":saldo}
        ).json())

    elif pilih=="5":
        break