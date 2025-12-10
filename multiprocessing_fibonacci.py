from multiprocessing import Process
import os
import time

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

# Paralel çalışan işlem
def islem_yap(sayi):
    fib = fibonacci(sayi)
    print(f"İşlemci: {os.getpid()} - n: {sayi}, Fib({sayi}): {fib}")
    time.sleep(1) 

if __name__ == "__main__":
    print("Çoklu İşlemci (Multiprocessing) Başlıyor...\n")


    sayilar = [30, 31, 32, 33, 34]
    islemler = []


    for sayi in sayilar:
        islem = Process(target=islem_yap, args=(sayi,))
        islemler.append(islem)
        islem.start()

    for islem in islemler:
        islem.join()

    print("\nTüm İşlemler Tamamlandı!")
