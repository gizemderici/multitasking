from multiprocessing import Process
import threading
import time

# Paralel hesaplama fonksiyonu
def faktoriyel_hesapla(sayi):
    sonuc = 1
    for i in range(1, sayi + 1):
        sonuc *= i

    print(f"Hesaplanıyor (Thread/Process ID: {threading.get_ident()}): {sayi}! = {sonuc}")
    time.sleep(1)  # Simüle edilen işlem süresi

# Çoklu programlama (threads)
def coklu_programlama():
    sayilar = [3, 4, 5, 6, 7]
    print("Çoklu Programlama Başladı (Thread)...\n")

    threads = []
    for sayi in sayilar:
        t = threading.Thread(target=faktoriyel_hesapla, args=(sayi,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print("\nÇoklu Programlama Tamamlandı!")

# Çoklu işlemci (processes)
def coklu_islemci():
    sayilar = [3, 4, 5, 6, 7]
    print("\nÇoklu İşlemci Başladı (Process)...\n")

    processes = []
    for sayi in sayilar:
        p = Process(target=faktoriyel_hesapla, args=(sayi,))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    print("\nÇoklu İşlemci Tamamlandı!")

if __name__ == "__main__":
    coklu_programlama()
    coklu_islemci()
