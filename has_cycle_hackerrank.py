def has_cycle(head):
    lento = head
    rapido = head

    while rapido is not None and rapido.next is not None:
        lento = lento.next
        rapido = rapido.next.next
        if lento == rapido:
            return True

    return False
