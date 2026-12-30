import pytest

from routes_pastos import resumo_movimentacao, validar_movimentacao_pasto


def test_rejeita_origem_igual_ao_destino():
    with pytest.raises(ValueError, match="origem e destino"):
        validar_movimentacao_pasto("P01", "P01", {"P01", "P02"})


def test_rejeita_destino_inativo():
    with pytest.raises(ValueError, match="destino"):
        validar_movimentacao_pasto("", "P99", {"P01", "P02"})


def test_aceita_origem_vazia_e_destino_ativo():
    assert validar_movimentacao_pasto("", "P02", {"P01", "P02"}) is None


def test_resumo_movimentacao_inclui_lotacao_e_brincos():
    pastos = [{"id": "P01", "nome": "Mina", "cab": 4, "nivel": "lotado", "animais_dados": [
        {"id": "A01", "brinco": "Azul 01"}
    ]}]
    resumo = resumo_movimentacao(pastos, capacidade=1.0)
    assert resumo[0]["cab"] == 4
    assert resumo[0]["lotado"] is True
    assert resumo[0]["brincos"] == ["Azul 01"]
