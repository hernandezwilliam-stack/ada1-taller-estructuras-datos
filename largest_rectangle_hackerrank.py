def largestRectangle(h):
    pila = []
    max_area = 0
    n = len(h)

    for i in range(n):
        while pila and h[pila[-1]] > h[i]:
            altura = h[pila.pop()]
            ancho = i if not pila else i - pila[-1] - 1
            area = altura * ancho
            if area > max_area:
                max_area = area
        pila.append(i)

    while pila:
        altura = h[pila.pop()]
        ancho = n if not pila else n - pila[-1] - 1
        area = altura * ancho
        if area > max_area:
            max_area = area

    return max_area
