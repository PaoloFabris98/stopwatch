import stopwatch
import time

def main():
    sw = stopwatch.StopWatch()
    
    print("Avvio del cronometro per 2 secondi...")
    sw.start()
    time.sleep(2)
    sw.stop()
    print(f"Tempo trascorso: {sw.get_elapsed_time():.2f} secondi")
    
    print("Riprendo per altri 1.5 secondi...")
    sw.start()
    time.sleep(1.5)
    sw.stop()
    print(f"Tempo totale: {sw.get_elapsed_time():.2f} secondi")
    
    print("Orario attuale:", sw.display_time())
    
    print("Resetto il cronometro...")
    sw.reset()
    print(f"Tempo dopo reset: {sw.get_elapsed_time():.2f} secondi")



if __name__ == "__main__":
    main()