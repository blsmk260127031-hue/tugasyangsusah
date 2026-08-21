nilai = 120

match nilai:
    case nilai if nilai >= 90:
        print("grade A")
    case nilai if nilai >= 80:
        print("grade B")
    case nilai if nilai >= 70:
        print("grade C")
    case nilai if nilai >= 60:
        print("grade D")
    case nilai if nilai >= 100:
        print("eror")