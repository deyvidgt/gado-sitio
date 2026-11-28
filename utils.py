#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
database.py / utils.py — Robust sanitization, formatting, and calculation helpers
Provides robust sanitization for NaN, None, "nan", "None", numbers, currency, weights,
and unified calculation helpers for financial results, CTCab, rainfall aggregation, etc.
"""

from __future__ import annotations
import math
import numbers
import pandas as pd
from datetime import datetime, date

def sanitize_value(val, default=0.0):
    """
    Robust sanitization for NaN, None, "nan", "None", empty strings, etc.
    Returns default (or 0.0 / '') if invalid.
    """
    if val is None:
        return default
    
    if isinstance(val, (float, int)):
        if math.isnan(val) or math.isinf(val):
            return default
        return val

    if isinstance(val, str):
        v_stripped = val.strip()
        v_lower = v_stripped.lower()
        if not v_stripped or v_lower in ("nan", "none", "null", "undefined", "n/a", "-"):
            return default
        
        # Try parsing as float/int
        try:
            # Handle Brazilian currency format "1.234,56" or "1234.56"
            if "," in v_stripped and "." in v_stripped:
                # check which one comes last
                if v_stripped.rfind(",") > v_stripped.rfind("."):
                    # Brazilian format: 1.234,56 -> 1234.56
                    cleaned = v_stripped.replace(".", "").replace(",", ".")
                else:
                    # US format: 1,234.56 -> 123456
                    cleaned = v_stripped.replace(",", "")
            elif "," in v_stripped:
                cleaned = v_stripped.replace(",", ".")
            else:
                cleaned = v_stripped
            
            f = float(cleaned)
            if math.isnan(f) or math.isinf(f):
                return default
            return int(f) if f.is_integer() and isinstance(default, int) else f
        except (ValueError, TypeError):
            # If default is numeric and string couldn't be parsed, return default
            if isinstance(default, (int, float)):
                return default
            return val

    # For other types, try conversion if default is numeric
    if isinstance(default, (int, float)):
        try:
            f = float(val)
            if math.isnan(f) or math.isinf(f):
                return default
            return int(f) if f.is_integer() and isinstance(default, int) else f
        except (ValueError, TypeError):
            return default

    return val

def sanitize_float(val, default=0.0) -> float:
    res = sanitize_value(val, default=default)
    try:
        return float(res)
    except (ValueError, TypeError):
        return float(default)

def sanitize_int(val, default=0) -> int:
    res = sanitize_value(val, default=default)
    try:
        return int(float(res))
    except (ValueError, TypeError):
        return int(default)

def sanitize_str(val, default="") -> str:
    res = sanitize_value(val, default=default)
    if res is None:
        return default
    return str(res).strip()

def format_currency(val) -> str:
    """Format number as Brazilian Currency: R$ 1.234,56"""
    f = sanitize_float(val, 0.0)
    return f"R$ {f:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def format_number(val, decimals=2) -> str:
    """Format number with thousand separators and decimal places (pt_BR style)"""
    f = sanitize_float(val, 0.0)
    if decimals == 0:
        s = f"{int(round(f)):,}"
    else:
        s = f"{f:,.{decimals}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")

def format_weight(val) -> str:
    """Format weight in kg"""
    f = sanitize_float(val, 0.0)
    return f"{format_number(f, 1)} kg"

def calcular_ctcab(cmp: float, gpcab: float) -> float:
    """Custo Total por Cabeça = CMP + GPCab"""
    return sanitize_float(cmp) + sanitize_float(gpcab)

def calcular_resultado_financeiro(receita: float, custo_compra: float, custo_gastos: float) -> dict:
    """
    Unified financial result calculation:
    receita - custo_compra - custo_gastos
    Returns dict with receita, custo_total, resultado, margem (%)
    """
    rec = sanitize_float(receita)
    cc = sanitize_float(custo_compra)
    cg = sanitize_float(custo_gastos)
    custo_total = cc + cg
    resultado = rec - custo_total
    margem = (resultado / rec * 100.0) if rec > 0 else 0.0
    return {
        "receita": rec,
        "custo_compra": cc,
        "custo_gastos": cg,
        "custo_total": custo_total,
        "resultado": resultado,
        "margem": margem
    }

def agregar_chuvas(df_chuvas: pd.DataFrame) -> dict:
    """
    Unified rainfall aggregation helper.
    Expects DataFrame with columns like 'Data' and 'Mm' or 'Volume'.
    Returns total, media, max, etc.
    """
    if df_chuvas is None or df_chuvas.empty:
        return {"total": 0.0, "media": 0.0, "maximo": 0.0, "registros": 0}
    
    col_mm = None
    for c in ["Mm", "Volume", "Precipitacao", "mm", "volume"]:
        if c in df_chuvas.columns:
            col_mm = c
            break
            
    if not col_mm:
        return {"total": 0.0, "media": 0.0, "maximo": 0.0, "registros": len(df_chuvas)}
        
        vals = [sanitize_float(x) for x in df_chuvas[col_mm]]
        total = sum(vals)
        registros = len(vals)
        media = total / registros if registros > 0 else 0.0
        maximo = max(vals) if vals else 0.0
        
        return {
            "total": round(total, 2),
            "media": round(media, 2),
            "maximo": round(maximo, 2),
            "registros": registros
        }
