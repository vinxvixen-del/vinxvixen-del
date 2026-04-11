import os

def organizar_estudio():
    carpetas = ['BEATS_TRAP', 'VOCALS', 'REGGAETON_VIBES', 'MASTER_VIDEO']
    for c in carpetas:
        if not os.path.exists(c):
            os.makedirs(c)
            print(f"--- Canal [{c}] Inicializado ---")

if __name__ == "__main__":
    print("--- VINMIX STUDIO V1.0 - Iniciando Consola ---")
    organizar_estudio()
