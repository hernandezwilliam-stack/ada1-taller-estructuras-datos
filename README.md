# Taller de Estructuras de Datos - ADA I

Soluciones en Python 3 para los dos problemas propuestos en el punto 5 del taller de estructuras de datos (Análisis y Diseño de Algoritmos I, Universidad del Valle).

## Problemas

### 1. Detect Whether a Linked List Contains a Cycle
- Archivo: `detect_cycle.py`
- Enunciado: [HackerRank - Detect Whether a Linked List Contains a Cycle](https://www.hackerrank.com/challenges/detect-whether-a-linked-list-contains-a-cycle/problem?isFullScreen=true)
- Enfoque: Algoritmo de Floyd (dos punteros, lento y rápido).
- Complejidad: tiempo $O(n)$, espacio adicional $O(1)$.

### 2. Largest Rectangle
- Archivo: `largest_rectangle.py`
- Enunciado: [HackerRank - Largest Rectangle](https://www.hackerrank.com/challenges/largest-rectangle/problem)
- Enfoque: Pila monótona creciente de índices para calcular el ancho máximo de cada barra.
- Complejidad: tiempo $O(n)$, espacio adicional $O(n)$.

## Pruebas locales

Cada archivo incluye casos de prueba básicos ejecutables directamente con Python 3:

```bash
python3 detect_cycle.py
python3 largest_rectangle.py
```
