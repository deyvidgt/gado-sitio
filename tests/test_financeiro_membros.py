import pandas as pd

from routes_financeiro_novo import membros_para_financeiro


def test_membros_para_financeiro_recalcula_quando_cache_vazio(monkeypatch):
    esperado = {"Mae": {"resultado": 123.0}}
    monkeypatch.setattr(
        "routes_financeiro_novo.calcular_todos_membros",
        lambda *args: esperado,
    )
    dados = {chave: pd.DataFrame() for chave in ("Vendas", "Compras", "Gastos", "Manejo")}

    assert membros_para_financeiro({}, dados) == esperado


def test_membros_para_financeiro_preserva_cache_preenchido(monkeypatch):
    cache = {"Deyvid": {"resultado": 50.0}}
    monkeypatch.setattr(
        "routes_financeiro_novo.calcular_todos_membros",
        lambda *args: (_ for _ in ()).throw(AssertionError("não deveria recalcular")),
    )
    dados = {chave: pd.DataFrame() for chave in ("Vendas", "Compras", "Gastos", "Manejo")}

    assert membros_para_financeiro(cache, dados) is cache
