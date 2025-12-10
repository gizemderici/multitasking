import asyncio
import threading
from datetime import datetime

def timestamp():
    return datetime.now().strftime("%H:%M:%S")
# Program 1 
async def program1():
    print(f"[{timestamp()}] Program 1 → Başladı")
    
    for i in range(5):
        print(f"[{timestamp()}] Program 1 → Adım {i}")
        await asyncio.sleep(1)

    print(f"[{timestamp()}] Program 1 → Bitti")

# Program 2 
async def program2():
    print(f"[{timestamp()}] Program 2 → Başladı")

    for i in range(5):
        print(f"[{timestamp()}] Program 2 → Adım {i}")
        await asyncio.sleep(1)

    print(f"[{timestamp()}] Program 2 → Bitti")

# Async fonksiyonları thread içinde çalıştırma
def run_async(coro):
    asyncio.run(coro)

# Ana program
if __name__ == "__main__":

    print(f"[{timestamp()}] Ana Program → Threadler oluşturuluyor...")

    t1 = threading.Thread(target=run_async, args=(program1(),), name="Thread-Program1")
    t2 = threading.Thread(target=run_async, args=(program2(),), name="Thread-Program2")

    print(f"[{timestamp()}] Ana Program → Threadler başlatılıyor...")

    t1.start()
    t2.start()

    # Tamamlanmalarını bekle
    t1.join()
    t2.join()

    print(f"[{timestamp()}] Ana Program → Tüm programlar tamamlandı!")
