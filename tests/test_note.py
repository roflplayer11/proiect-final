import pytest

from note import calificativ, media, promovat


def test_media_aritmetica():
    assert media([8, 9, 10]) == 9.0


def test_media_ponderata():
    # examenul (pondere 0.6) contează mai mult decât curentele (0.4)
    assert media([6, 10], [0.4, 0.6]) == 8.4


def test_media_lista_goala():
    with pytest.raises(ValueError):
        media([])


def test_nota_in_afara_intervalului():
    with pytest.raises(ValueError):
        media([11, 9])


def test_ponderi_gresite():
    with pytest.raises(ValueError):
        media([7, 8], [1])


@pytest.mark.parametrize(
    "m, asteptat",
    [(9.5, "excelent"), (7.0, "bine"), (5.0, "suficient"), (4.99, "insuficient")],
)
def test_calificativ(m, asteptat):
    assert calificativ(m) == asteptat


def test_promovat():
    assert promovat(5)
    assert not promovat(4.5)
