"""¿Cuánto baja el error con cada pieza revisada? Revisar primero lo dudoso, comparado con revisar al azar.

Usa la misma muestra revisada por personas y los mismos pesos por banda que ``review_policy``. No elige el punto de
paro: eso lo hace la política con los costos. Enseña cuánto cuesta cada error adicional que se encuentra.
"""
from __future__ import annotations

import numpy as np
import pandas as pd


def curve(df: pd.DataFrame, w: pd.Series) -> pd.DataFrame:
    """Errores que quedan sin ver después de revisar n piezas, de la más dudosa a la más segura (n = 0 … total)."""
    order = np.argsort(df["confianza"].to_numpy(), kind="stable")
    found = np.concatenate([[0.0], np.cumsum((w * df["error"]).to_numpy(float)[order])])
    n, total = np.arange(len(df) + 1), found[-1]
    return pd.DataFrame({"revisadas": n, "quedan": total - found, "quedan_al_azar": total * (1 - n / len(df))})


def needed(c: pd.DataFrame, share: float) -> int:
    """Piezas que hay que revisar para encontrar esa parte de los errores (0.9 = nueve de cada diez)."""
    total = c["quedan"].iloc[0]
    return int(c.loc[c["quedan"] <= total * (1 - share) + 1e-9, "revisadas"].iloc[0])


def effort(c: pd.DataFrame, block: int = 200) -> pd.DataFrame:
    """Piezas revisadas por cada error encontrado, por bloques: al principio pocas, al final muchas."""
    edges = np.unique(np.append(np.arange(0, len(c) - 1, block), len(c) - 1))
    left = c["quedan"].to_numpy()[edges]
    found = left[:-1] - left[1:]
    with np.errstate(divide="ignore"):
        per = np.where(found > 1e-9, np.diff(edges) / np.maximum(found, 1e-9), np.inf)
    return pd.DataFrame({"desde": edges[:-1] + 1, "hasta": edges[1:], "errores": found, "piezas_por_error": per})
