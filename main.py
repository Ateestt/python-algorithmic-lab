from src.algorithms.search import linear_search

def main():
    print("¡Laboratorio inicializado y listo!")
    data = [10, 20, 30, 40, 50, 60, 70]
    target = 40
    result = linear_search(data, target)
    print(f"Elemento encontrado en el índice: {result}")


if __name__ == "__main__":
    main()
