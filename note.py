"""Calculator de note: media ponderată și calificativul pentru o disciplină."""


def media(note, ponderi=None):
    """Întoarce media notelor, rotunjită la două zecimale.

    Fără ponderi se calculează media aritmetică. Cu ponderi, fiecare notă
    contează proporțional cu ponderea ei.
    """
    if not note:
        raise ValueError("Lista de note este goală")
    for n in note:
        if not 1 <= n <= 10:
            raise ValueError(f"Nota {n} nu este între 1 și 10")
    if ponderi is None:
        return round(sum(note) / len(note), 2)
    if len(ponderi) != len(note):
        raise ValueError("Numărul de ponderi diferă de numărul de note")
    total = sum(ponderi)
    return round(sum(n * p for n, p in zip(note, ponderi)) / total, 2)


def calificativ(m):
    """Transformă media într-un calificativ."""
    if m >= 9:
        return "excelent"
    if m >= 7:
        return "bine"
    if m >= 5:
        return "suficient"
    return "insuficient"


def promovat(m):
    """Disciplina este promovată de la media 5."""
    return m >= 5


if __name__ == "__main__":
    note = [8, 9, 10]
    m = media(note)
    print(f"Note: {note}  media: {m}  calificativ: {calificativ(m)}")
