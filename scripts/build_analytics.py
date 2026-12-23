#!/usr/bin/env python3
"""Reproducible English Analytics, 5-Figure Suite, and Interactive Explorer Generator
for `awesome-quant-crypto-papers` (N = 155 curated works).

Generates:
  - data/analytics_summary.json
  - docs/figures/01_keytext_wordcloud.png
  - docs/figures/02_model_families_and_algorithms.png
  - docs/figures/03_reputation_tiers_and_github_leaders.png
  - docs/figures/04_temporal_evolution_and_market_heatmap.png
  - docs/figures/05_claimed_performance_landscape.png
  - docs/figures/06_popularity_vs_claims_and_rigor.png
  - docs/figures/07_claimed_vs_recalculated_reality.png
  - docs/index.html (self-contained, zero-CDN GitHub Pages interactive explorer)
"""

from __future__ import annotations

import json
import math
import os
import random
import re
import statistics
import textwrap
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List

os.environ.setdefault("MPLCONFIGDIR", "/tmp/mpl_awesome_quant_cache")

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
FIG_DIR = ROOT / "docs" / "figures"
CATALOG_PATH = DATA_DIR / "catalog.json"
BENCHMARKS_PATH = DATA_DIR / "claimed_benchmarks.json"
RECALC_PATH = DATA_DIR / "claimed_vs_recalculated.json"
SUMMARY_PATH = DATA_DIR / "analytics_summary.json"
HTML_PATH = ROOT / "docs" / "index.html"


def _avg_ranks(arr: np.ndarray) -> np.ndarray:
    order = np.argsort(arr, kind="mergesort")
    ranks = np.empty(len(arr), dtype=float)
    i = 0
    while i < len(arr):
        j = i
        while j + 1 < len(arr) and arr[order[j + 1]] == arr[order[i]]:
            j += 1
        avg_r = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = avg_r
        i = j + 1
    return ranks


def pearson_corr(x: List[float], y: List[float]) -> float:
    ax, ay = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    if len(ax) < 3 or np.std(ax) == 0 or np.std(ay) == 0:
        return float("nan")
    return float(np.corrcoef(ax, ay)[0, 1])


def spearman_corr(x: List[float], y: List[float]) -> float:
    ax, ay = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    if len(ax) < 3:
        return float("nan")
    return pearson_corr(_avg_ranks(ax).tolist(), _avg_ranks(ay).tolist())


# ---------------------------------------------------------------------------
# 1. Multi-Label Granular Technique & English Keytext Taxonomies
# ---------------------------------------------------------------------------

TECHNIQUE_RULES: List[tuple[str, List[str]]] = [
    ("Deep RL (PPO / SAC / DQN / Offline RL)", ["reinforcement learning", "deep rl", "drl", "ppo", "sac", "dqn", "ddpg", "a2c", "offline rl", "decision transformer", "q-transformer", "earnhft", "macrohft", "finrl", "tensortrade", "trademaster", "elegantrl", "qrl"]),
    ("Transformer / Self-Attention", ["transformer", "attention", "patchtst", "itransformer", "tft", "timesfm", "chronos", "moirai", "kronos", "tlob", "vit", "gtrxl", "stockformer", "master", "synthesizer"]),
    ("Stochastic / Bayesian / Generative (SDE-GAN)", ["stochastic", "sde", "bayesian", "gan", "volgan", "rough", "bergomi", "heston", "hawkes", "changepoint", "bocpd", "optimal transport", "martingale", "bsde"]),
    ("Backtesting, Execution & Portfolio Risk", ["backtest", "execution", "portfolio", "cvar", "kelly", "riskfolio", "nautilus", "vectorbt", "backtrader", "lean", "freqtrade", "hummingbot", "ccxt", "jesse"]),
    ("LLM & Multi-Agent Orchestration", ["llm", "multi-agent", "finllm", "fingpt", "bloomberggpt", "tradingagents", "fincon", "finmem", "finagent", "finrobot", "cryptotrade", "cryptomas", "ai-trader", "rd-agent", "alpha-gpt", "alphaagent"]),
    ("LSTM / RNN Sequence Models", ["lstm", "rnn", "gru", "qlstm", "recurrent"]),
    ("Quantum Finance / QML / Tensor Networks", ["quantum", "qaoa", "vqe", "qae", "qnn", "qlstm", "qgan", "qrc", "qiskit", "pennylane", "tensor network", "mps", "schrödinger"]),
    ("CNN & Limit Order Book (LOB) Microstructure", ["limit order book", "lob", "order flow imbalance", "ofi", "microstructure", "cnn", "inception", "book depth", "metaorder"]),
    ("Automated Alpha / Feature Discovery & MCTS", ["alpha mining", "formulaic alpha", "feature extraction", "feature generation", "mcts", "alphagen", "alphaforge", "alphaagent", "autoalpha", "openfe", "tsfresh", "factorgcl"]),
    ("GBDT & Tree Ensembles (LightGBM / XGBoost)", ["gbdt", "lightgbm", "xgboost", "catboost", "gradient boost", "random forest"]),
    ("Multi-Scale / Multi-Period Time Series", ["multi-scale", "multiscale", "multi-period", "timemixer", "timesnet", "msgnet", "fft", "frequency", "multi-horizon"]),
    ("Path Signatures, Singular Control & MPC", ["signature", "lévy area", "levy area", "no-trade", "singular", "convex optimization", "mpc", "aim portfolio", "propagator", "optimal stopping"]),
    ("Foundation Models & Zero-Shot Forecasting", ["foundation model", "zero-shot", "pre-trained", "pretrained", "timesfm", "chronos", "moirai", "kronos", "tabpfn"]),
    ("Causal Invariance, FDR / Knockoffs & PBO/DSR", ["invariant", "causal", "knockoff", "fdr", "cscv", "pbo", "deflated sharpe", "dsr", "3prf", "backtest overfitting"]),
    ("Intrinsic Time, DMD, Jump Models & TDA", ["directional changes", "intrinsic time", "dmd", "koopman", "jump model", "topological", "tda", "persistent homology", "dynamic grid"]),
    ("Decision-Focused Learning (SPO / DFL)", ["decision-focused", "spo+", "predict, then optimize", "pyepo", "differentiable kkt"]),
    ("LoRA, CoT & Reflective Agents", ["lora", "qlora", "reflection", "reflective", "debate", "chain-of-thought", "cot", "verbal reinforcement"]),
]

KEYTEXT_CONCEPTS: List[tuple[str, str, List[str]]] = [
    ("Bitcoin & Crypto Markets", "crypto", ["bitcoin", "btc", "crypto", "perpetual", "binance", "defi", "amm", "ethereum", "eth"]),
    ("Volatility & Regime Shifts", "vol", ["volatility", "regime", "non-stationary", "rough", "garch", "vix", "dvol", "jump"]),
    ("Transformers & Attention", "model", ["transformer", "attention", "patchtst", "itransformer", "tft", "tlob", "vit"]),
    ("Deep RL (PPO / SAC / DQN)", "rl", ["reinforcement learning", "deep rl", "ppo", "sac", "dqn", "ddpg", "actor-critic", "offline rl"]),
    ("Multi-Agent & FinLLM", "llm", ["multi-agent", "llm", "finllm", "fingpt", "debate", "reflection", "copilot"]),
    ("Portfolio & Risk Control", "metric", ["portfolio", "allocation", "cvar", "drawdown", "kelly", "risk parity", "mean-variance"]),
    ("Time-Series Forecasting", "data", ["time-series", "time series", "forecasting", "multi-horizon", "probabilistic"]),
    ("Sharpe & Risk-Adjusted Alpha", "metric", ["sharpe", "sortino", "calmar", "risk-adjusted", "information ratio"]),
    ("Transaction Costs & Friction", "infra", ["transaction cost", "commission", "slippage", "friction", "no-trade", "bps", "market impact"]),
    ("Limit Order Book (LOB)", "crypto", ["limit order book", "order book", "lob", "microstructure", "order flow", "ofi", "metaorder"]),
    ("Stochastic SDE / Bayesian / GAN", "vol", ["stochastic", "sde", "bayesian", "gan", "hawkes", "changepoint", "bsde"]),
    ("Quantum Finance & QML/QRL", "model", ["quantum", "qaoa", "qae", "qnn", "qlstm", "qgan", "tensor network", "schrödinger"]),
    ("Alpha Factor Mining", "metric", ["alpha", "factor", "rankic", "icir", "formulaic", "symbolic"]),
    ("Backtesting & Live Execution", "infra", ["backtest", "execution", "walk-forward", "order routing", "simulation", "event-driven"]),
    ("Funding Rate & Crypto Carry", "crypto", ["funding rate", "perpetual", "carry", "basis", "arbitrage", "liquidation"]),
    ("Financial News & Sentiment", "llm", ["sentiment", "news", "nlp", "text", "earnings", "multimodal"]),
    ("LSTM & Sequence Networks", "model", ["lstm", "rnn", "gru", "sequence"]),
    ("Implied Volatility & Hedging", "vol", ["implied volatility", "ivs", "hedging", "option", "gamma", "vega", "arbitrage-free"]),
    ("Foundation Models & Zero-Shot", "model", ["foundation model", "zero-shot", "pre-trained", "kronos", "timesfm", "chronos", "moirai", "tabpfn"]),
    ("GBDT & Tabular Ensembles", "model", ["gbdt", "lightgbm", "xgboost", "catboost", "gradient boost"]),
    ("Path Signatures & Convex MPC", "rl", ["signature", "lévy area", "convex", "mpc", "singular control", "optimal stopping"]),
    ("Causal Screening, FDR & PBO/DSR", "metric", ["causal", "invariant", "knockoff", "fdr", "pbo", "cscv", "deflated sharpe", "overfitting"]),
    ("Multi-Scale & Frequency (FFT)", "data", ["multi-scale", "multiscale", "multi-period", "fft", "spectral", "dmd", "koopman"]),
    ("On-Chain & Whale Analytics", "crypto", ["on-chain", "whale", "mev", "mempool", "hashrate", "cryptoquant", "dex"]),
    ("High-Frequency Trading (HFT)", "crypto", ["high-frequency", "high frequency", "hft", "market making", "avellaneda"]),
    ("Decision-Focused Learning (SPO)", "rl", ["decision-focused", "spo+", "predict, then optimize", "pyepo"]),
]

PALETTE_BY_GROUP = {
    "model": "#38BDF8",   # Sky Cyan
    "rl": "#FBBF24",      # Warm Amber
    "crypto": "#34D399",  # Emerald Green
    "llm": "#C084FC",     # Vibrant Violet
    "vol": "#FB7185",     # Coral Rose
    "metric": "#60A5FA",  # Royal Blue
    "infra": "#2DD4BF",   # Teal
    "data": "#A3E635",    # Lime
}


def extract_techniques(rec: Dict[str, Any]) -> List[str]:
    blob = f"{rec.get('title','')} {rec.get('approaches','')} {rec.get('summary','')} {rec.get('model_family','')}".lower()
    hits = [name for name, kws in TECHNIQUE_RULES if any(kw in blob for kw in kws)]
    return hits or ["Quantitative Methods & Financial ML"]


def compute_keytexts(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    out = []
    for label, group, kws in KEYTEXT_CONCEPTS:
        doc_hits = 0
        mention_hits = 0
        for r in records:
            blob = f"{r.get('title','')} {r.get('approaches','')} {r.get('summary','')} {r.get('key_findings','')}".lower()
            matched = False
            for kw in kws:
                c = blob.count(kw)
                if c > 0:
                    matched = True
                    mention_hits += c
            if matched:
                doc_hits += 1
        if doc_hits > 0:
            out.append(
                {
                    "term": label,
                    "group": group,
                    "doc_count": doc_hits,
                    "mentions": mention_hits,
                    "weight": round(doc_hits * 1.35 + math.sqrt(mention_hits) * 1.8, 2),
                }
            )
    out.sort(key=lambda x: (-x["weight"], -x["doc_count"]))
    return out


# ---------------------------------------------------------------------------
# 2. Dark-Slate Publication Styling & Fonts
# ---------------------------------------------------------------------------

def setup_mpl_style() -> None:
    plt.rcParams.update(
        {
            "figure.facecolor": "#0B1120",
            "axes.facecolor": "#111827",
            "axes.edgecolor": "#334155",
            "axes.labelcolor": "#E2E8F0",
            "text.color": "#F8FAFC",
            "xtick.color": "#CBD5E1",
            "ytick.color": "#E2E8F0",
            "grid.color": "#1E293B",
            "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
            "axes.titlesize": 13,
            "axes.labelsize": 11,
        }
    )


def load_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/HelveticaNeue.ttc",
        "/System/Library/Fonts/Helvetica.ttc",
        "/Library/Fonts/Arial Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ]
    for p in candidates:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size=size)
            except Exception:
                continue
    return ImageFont.load_default()


# ---------------------------------------------------------------------------
# 3. Chart 1: English Keytext WordCloud
# ---------------------------------------------------------------------------

def render_wordcloud(keytexts: List[Dict[str, Any]], out_path: Path, total_docs: int) -> None:
    width, height = 2400, 1380
    bg_color = (11, 17, 32)
    img = Image.new("RGB", (width, height), bg_color)
    draw = ImageDraw.Draw(img)

    header_h = 135
    footer_h = 85
    usable_top = header_h + 15
    usable_bottom = height - footer_h - 15

    title_font = load_font(44)
    sub_font = load_font(24)
    legend_font = load_font(21)

    draw.text(
        (60, 34),
        "Awesome Quant & Crypto AI Research — Weighted Concept & Methodology Cloud",
        fill=(248, 250, 252),
        font=title_font,
    )
    draw.text(
        (60, 90),
        f"Document-Frequency Weighted Technical Taxonomy Across {total_docs} Curated Academic Papers & Open-Source Frameworks",
        fill=(148, 163, 184),
        font=sub_font,
    )
    draw.line([(50, header_h), (width - 50, header_h)], fill=(30, 41, 59), width=2)

    occ = np.zeros((height, width), dtype=np.uint8)
    occ[:usable_top, :] = 1
    occ[usable_bottom:, :] = 1
    occ[:, :45] = 1
    occ[:, width - 45 :] = 1

    max_w = max(item["weight"] for item in keytexts)
    min_w = min(item["weight"] for item in keytexts)
    cx, cy = width // 2, (usable_top + usable_bottom) // 2
    rng = random.Random(42)

    for idx, item in enumerate(keytexts):
        norm = (item["weight"] - min_w) / max(max_w - min_w, 1e-6)
        font_size = int(28 + (norm ** 0.78) * 74)
        text_label = f"{item['term']} ({item['doc_count']})" if idx < 12 else item["term"]
        hex_col = PALETTE_BY_GROUP.get(item["group"], "#38BDF8")
        rgb_col = tuple(int(hex_col[i : i + 2], 16) for i in (1, 3, 5))

        placed = False
        for shrink in (1.0, 0.9, 0.8, 0.7):
            fsize = max(22, int(font_size * shrink))
            font = load_font(fsize)
            bbox = draw.textbbox((0, 0), text_label, font=font)
            tw = bbox[2] - bbox[0]
            th = bbox[3] - bbox[1]
            pad_x, pad_y = 16, 11
            bw, bh = tw + 2 * pad_x, th + 2 * pad_y

            start_angle = rng.uniform(0, 2 * math.pi)
            for step in range(4200):
                theta = start_angle + 0.22 * step
                radius = 4.2 * step * 0.22
                x = int(cx + radius * 1.72 * math.cos(theta) - bw // 2)
                y = int(cy + radius * 0.96 * math.sin(theta) - bh // 2)
                if x < 45 or y < usable_top or x + bw >= width - 45 or y + bh >= usable_bottom:
                    continue
                if np.any(occ[y : y + bh, x : x + bw]):
                    continue
                pill_fill = (19, 29, 51)
                pill_outline = (
                    int(rgb_col[0] * 0.35 + 25),
                    int(rgb_col[1] * 0.35 + 30),
                    int(rgb_col[2] * 0.35 + 45),
                )
                draw.rounded_rectangle(
                    [x + 3, y + 3, x + bw - 3, y + bh - 3],
                    radius=14,
                    fill=pill_fill,
                    outline=pill_outline,
                    width=2,
                )
                draw.text((x + pad_x - bbox[0], y + pad_y - bbox[1]), text_label, fill=rgb_col, font=font)
                occ[y : y + bh, x : x + bw] = 1
                placed = True
                break
            if placed:
                break

    draw.line([(50, usable_bottom + 8), (width - 50, usable_bottom + 8)], fill=(30, 41, 59), width=2)
    legend_items = [
        ("Transformers / DL / Quantum", "model"),
        ("RL & Optimal Control", "rl"),
        ("Crypto / Perps / LOB", "crypto"),
        ("Multi-Agent & FinLLM", "llm"),
        ("Volatility & Stochastic", "vol"),
        ("Portfolio & Alpha Metrics", "metric"),
        ("Execution & Costs", "infra"),
    ]
    lx, ly = 60, usable_bottom + 28
    for lname, lgrp in legend_items:
        hcol = PALETTE_BY_GROUP[lgrp]
        rcol = tuple(int(hcol[i : i + 2], 16) for i in (1, 3, 5))
        draw.ellipse([lx, ly + 4, lx + 18, ly + 22], fill=rcol)
        draw.text((lx + 26, ly), lname, fill=(203, 213, 225), font=legend_font)
        tb = draw.textbbox((0, 0), lname, font=legend_font)
        lx += (tb[2] - tb[0]) + 48

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG", optimize=True)


# ---------------------------------------------------------------------------
# 4. Chart 2: Model Families & Multi-Label Algorithm Frequency
# ---------------------------------------------------------------------------

def render_model_distribution(records: List[Dict[str, Any]], tech_counts: Counter, out_path: Path) -> None:
    setup_mpl_style()
    fam_counts = Counter(r["model_family"] for r in records)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(19.5, 8.8), dpi=160)
    fig.subplots_adjust(wspace=0.58, left=0.21, right=0.97, top=0.86, bottom=0.10)
    fig.suptitle(
        f"Quantitative & Crypto AI Landscape (N = {len(records)}) — Primary Model Families & Multi-Label Algorithms",
        fontsize=16,
        fontweight="bold",
        y=0.96,
    )

    fams_sorted = sorted(fam_counts.items(), key=lambda x: x[1])
    f_labels = [textwrap.fill(k, width=34) if len(k) > 36 else k for k, _ in fams_sorted]
    f_vals = [v for _, v in fams_sorted]
    f_colors = ["#2DD4BF", "#FB7185", "#34D399", "#60A5FA", "#C084FC", "#FBBF24", "#38BDF8", "#A3E635", "#F97316", "#E879F9", "#818CF8"][: len(f_labels)]

    bars1 = ax1.barh(f_labels, f_vals, color=f_colors, height=0.62, edgecolor="#0F172A")
    ax1.set_title(f"A) Primary Architectural Family (Mutually Exclusive, N = {len(records)})", fontweight="bold", pad=12)
    ax1.set_xlabel("Number of Curated Papers / Frameworks")
    ax1.grid(axis="x", linestyle="--", alpha=0.55)
    ax1.set_xlim(0, max(f_vals) * 1.30)
    for b, v in zip(bars1, f_vals):
        pct = (v / len(records)) * 100
        ax1.text(v + 0.35, b.get_y() + b.get_height() / 2, f"{v} ({pct:.1f}%)", va="center", fontsize=9.8, fontweight="bold", color="#F8FAFC")

    tech_sorted = sorted(tech_counts.items(), key=lambda x: x[1])
    t_labels = [k for k, _ in tech_sorted]
    t_vals = [v for _, v in tech_sorted]
    bars2 = ax2.barh(t_labels, t_vals, color="#38BDF8", height=0.64, alpha=0.9, edgecolor="#0F172A")
    for idx, b in enumerate(bars2):
        if idx >= len(bars2) - 3:
            b.set_color("#FBBF24")
    ax2.set_title("B) Granular Technique & Algorithm Frequency (Multi-Label Hybrid Tagging)", fontweight="bold", pad=12)
    ax2.set_xlabel(f"Entries Utilizing Technique (Out of {len(records)})")
    ax2.grid(axis="x", linestyle="--", alpha=0.55)
    ax2.set_xlim(0, max(t_vals) * 1.25)
    for b, v in zip(bars2, t_vals):
        pct = (v / len(records)) * 100
        ax2.text(v + 0.5, b.get_y() + b.get_height() / 2, f"{v} ({pct:.0f}%)", va="center", fontsize=9.6, fontweight="bold", color="#F8FAFC")

    fig.savefig(out_path, facecolor=fig.get_facecolor())
    plt.close(fig)


# ---------------------------------------------------------------------------
# 5. Chart 3: Reputation Tiers & Top 18 GitHub Star Leaders
# ---------------------------------------------------------------------------

def render_reputation_distribution(records: List[Dict[str, Any]], out_path: Path) -> None:
    setup_mpl_style()
    tiers_order = [
        "Tier 1: Ecosystem Mega-Hits (20k+ Stars / 5k+ Citations)",
        "Tier 2: Industry & Academic Landmarks (5k–20k Stars / 1k+ Citations)",
        "Tier 3: High-Impact Benchmarks & References (1k–5k Stars / 300+ Citations)",
        "Tier 4: Frontier Academic & Specialist Models (Top Venues / Niche)",
    ]
    short_tiers = [
        "Tier 1: Ecosystem Mega-Hits\n(20k+ Stars / 5k+ Citations)",
        "Tier 2: Industry & Academic\nLandmarks (5k–20k Stars / 1k+ Cit.)",
        "Tier 3: High-Impact References\n(1k–5k Stars / 300+ Citations)",
        "Tier 4: Frontier Academic &\nSpecialist Models",
    ]
    types_order = ["paper+repo", "paper", "repo"]
    type_labels = {"paper+repo": "Academic Paper + Open-Source Repo", "paper": "Academic Paper Only", "repo": "Open-Source Framework / Repo Only"}
    type_colors = {"paper+repo": "#38BDF8", "paper": "#C084FC", "repo": "#34D399"}

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(19.0, 8.5), dpi=160)
    fig.subplots_adjust(wspace=0.44, left=0.17, right=0.96, top=0.86, bottom=0.12)
    fig.suptitle(
        f"Research Impact & Open-Source Adoption (N = {len(records)}) — Reputation Tiers & GitHub Star Leaders",
        fontsize=16,
        fontweight="bold",
        y=0.96,
    )

    y_pos = np.arange(len(tiers_order))
    left_acc = np.zeros(len(tiers_order))
    for ktype in types_order:
        vals = np.array([sum(1 for r in records if r["reputation_tier"] == t and r["item_type"] == ktype) for t in tiers_order])
        ax1.barh(y_pos, vals, left=left_acc, height=0.55, label=type_labels[ktype], color=type_colors[ktype], edgecolor="#0B1120")
        for i, v in enumerate(vals):
            if v >= 3:
                ax1.text(left_acc[i] + v / 2, y_pos[i], str(v), ha="center", va="center", fontsize=10, fontweight="bold", color="#0B1120")
        left_acc += vals

    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(short_tiers)
    ax1.invert_yaxis()
    ax1.set_xlabel("Number of Curated Entries")
    ax1.set_title("A) Distribution by Reputation Tier & Source Modality", fontweight="bold", pad=12)
    ax1.set_xlim(0, max(left_acc) * 1.35)
    ax1.set_ylim(3.6, -0.85)
    ax1.grid(axis="x", linestyle="--", alpha=0.5)
    for i, tot in enumerate(left_acc):
        pct = (tot / len(records)) * 100
        ax1.text(tot + 0.8, y_pos[i], f"Total: {int(tot)} ({pct:.1f}%)", va="center", fontsize=9.8, fontweight="bold", color="#F8FAFC")
    ax1.legend(loc="upper right", facecolor="#1E293B", edgecolor="#475569", fontsize=9.2)

    with_stars = [r for r in records if (r.get("github_stars") or 0) > 0]
    top18 = sorted(with_stars, key=lambda r: r["github_stars"], reverse=True)[:18][::-1]

    def short_repo_name(r: Dict[str, Any]) -> str:
        url = r.get("repo_url") or ""
        if "github.com/" in url:
            tail = url.split("github.com/", 1)[1].strip("/")
            return tail[:30]
        return r["title"][:28]

    names18 = [short_repo_name(r) for r in top18]
    stars18 = [r["github_stars"] for r in top18]
    bar_cols = ["#34D399" if "Bitcoin" in r["target_market"] else "#FBBF24" if "Multi-Asset" in r["target_market"] else "#38BDF8" for r in top18]

    bars2 = ax2.barh(names18, stars18, color=bar_cols, height=0.66, edgecolor="#0B1120")
    ax2.set_xscale("log")
    ax2.set_xlim(4000, max(stars18) * 3.1)
    ax2.set_title("B) Top 18 Most-Starred Open-Source Quant & Crypto Repos (Log Scale)", fontweight="bold", pad=12)
    ax2.set_xlabel("GitHub Stars (Log Scale) — Green: Crypto | Amber: Multi-Asset | Blue: Equities/ML")
    ax2.grid(axis="x", linestyle="--", alpha=0.5)
    for b, s in zip(bars2, stars18):
        ax2.text(s * 1.07, b.get_y() + b.get_height() / 2, f"{s:,} Stars", va="center", fontsize=9.0, fontweight="bold", color="#F8FAFC")

    fig.savefig(out_path, facecolor=fig.get_facecolor())
    plt.close(fig)


# ---------------------------------------------------------------------------
# 6. Chart 4: Temporal Paradigm Evolution & Model x Market Heatmap
# ---------------------------------------------------------------------------

def render_temporal_and_heatmap(records: List[Dict[str, Any]], out_path: Path) -> None:
    setup_mpl_style()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(19.0, 8.4), dpi=160)
    fig.subplots_adjust(wspace=0.48, left=0.07, right=0.97, top=0.86, bottom=0.15)
    fig.suptitle(
        f"Temporal Paradigm Shift & Market Coverage (N = {len(records)}) — 2007–2026 Research Evolution",
        fontsize=16,
        fontweight="bold",
        y=0.96,
    )

    eras = [
        ("2007–2019\nFoundations &\nMicrostructure", lambda y: y <= 2019),
        ("2020–2021\nFinRL, IVS &\nDecision Trans.", lambda y: 2020 <= y <= 2021),
        ("2022–2023\nOffline RL, QML\n& FinLLM", lambda y: 2022 <= y <= 2023),
        ("2024\nTSFMs & Multi-\nAgent Boom", lambda y: y == 2024),
        ("2025–2026\nAutonomous Alpha\n& Mesoscale", lambda y: y >= 2025),
    ]
    cat_groups = [
        ("Quantum Finance & QML", lambda r: "Quantum" in r["model_family"], "#FB7185"),
        ("Mesoscale Math, CPD & Control", lambda r: "Mesoscale" in r["model_family"] or "Changepoint" in r["model_family"], "#818CF8"),
        ("Outcome-Driven Alpha & Causal", lambda r: "Outcome-Driven" in r["model_family"], "#F97316"),
        ("Multi-Agent & FinLLM", lambda r: "FinLLM" in r["model_family"], "#C084FC"),
        ("Transformers & TSFMs", lambda r: "TSFM" in r["model_family"], "#38BDF8"),
        ("Deep RL, LOB & Volatility IVS", lambda r: any(x in r["model_family"] for x in ["Deep RL", "LOB", "Volatility"]), "#FBBF24"),
        ("GBDT, Tabular ML & Backtest Infra", lambda r: any(x in r["model_family"] for x in ["GBDT", "Backtesting"]), "#34D399"),
    ]

    x_pos = np.arange(len(eras))
    bottom_acc = np.zeros(len(eras))
    for gname, gpred, gcol in cat_groups:
        vals = np.array([sum(1 for r in records if epred(int(r.get("year") or 2024)) and gpred(r)) for _, epred in eras])
        ax1.bar(x_pos, vals, bottom=bottom_acc, width=0.56, label=gname, color=gcol, edgecolor="#0B1120")
        for i, v in enumerate(vals):
            if v >= 3:
                ax1.text(x_pos[i], bottom_acc[i] + v / 2, str(v), ha="center", va="center", fontsize=9.8, fontweight="bold", color="#0B1120")
        bottom_acc += vals

    for i, tot in enumerate(bottom_acc):
        ax1.text(x_pos[i], tot + 0.8, f"{int(tot)}", ha="center", fontsize=10.5, fontweight="bold")
    ax1.set_xticks(x_pos)
    ax1.set_xticklabels([e[0] for e in eras], fontsize=9.3)
    ax1.set_ylabel("Number of Curated Entries")
    ax1.set_ylim(0, max(bottom_acc) * 1.42)
    ax1.set_title("A) Quantitative AI Paradigm Evolution Across Research Eras", fontweight="bold", pad=12)
    ax1.grid(axis="y", linestyle="--", alpha=0.5)
    ax1.legend(loc="upper center", ncol=2, facecolor="#1E293B", edgecolor="#475569", fontsize=8.4)

    fams = [
        "Quantum Finance, QML / QDL & Quantum Mathematics",
        "Mesoscale (1h–8h) Mathematical Trading, Path Signatures & Singular Control",
        "Transformers & Time-Series Foundation Models (TSFM)",
        "Outcome-Driven Feature Discovery, Multi-Horizon Alpha & Causal Screening",
        "Changepoint Detection (CPD), Optimal Stopping, Hawkes & Leverage Control",
        "Multi-Agent & Financial LLMs (FinLLM)",
        "Deep RL & RL-Transformer Hybrids",
        "GBDT, Tabular ML & Statistical / Deep Forecasting",
        "Backtesting, Execution & Portfolio Infrastructure",
        "Implied Volatility Surfaces (IVS), Deep Hedging & Neural SDEs",
        "LOB Microstructure & High-Frequency Deep Learning",
    ]
    short_fams = [
        "Quantum Finance & QML",
        "Mesoscale Math & Control",
        "Transformers & TSFM",
        "Outcome-Driven Alpha",
        "CPD, Hawkes & Leverage",
        "Multi-Agent & FinLLM",
        "Deep RL & RL-Trans.",
        "GBDT & Tabular ML",
        "Backtesting & Infra",
        "IVS, Hedging & SDE",
        "LOB & HFT Deep Learning",
    ]
    markets = [
        "Bitcoin & Crypto-Focused",
        "Multi-Asset (Crypto + Equities + Futures)",
        "Equities & General Financial / RL",
        "Options & Volatility Derivatives",
    ]
    short_markets = [
        "Bitcoin &\nCrypto-Focused",
        "Multi-Asset\n(Crypto+Eq+Fut)",
        "Equities &\nGeneral RL",
        "Options &\nVolatility",
    ]

    mat = np.zeros((len(fams), len(markets)), dtype=int)
    for i, fm in enumerate(fams):
        for j, mk in enumerate(markets):
            mat[i, j] = sum(1 for r in records if r["model_family"] == fm and r["target_market"] == mk)

    im = ax2.imshow(mat, cmap="YlGnBu", aspect="auto")
    ax2.set_xticks(np.arange(len(markets)))
    ax2.set_xticklabels(short_markets, fontsize=9.5)
    ax2.set_yticks(np.arange(len(fams)))
    ax2.set_yticklabels(short_fams, fontsize=9.8)
    ax2.set_title("B) Model Family × Target Market Concentration Heatmap", fontweight="bold", pad=12)

    max_cell = max(1, mat.max())
    for i in range(len(fams)):
        for j in range(len(markets)):
            val = mat[i, j]
            txt_col = "#F8FAFC" if val > max_cell * 0.48 else "#0F172A"
            ax2.text(j, i, str(val), ha="center", va="center", fontsize=11.0, fontweight="bold", color=txt_col)

    cbar = fig.colorbar(im, ax=ax2, fraction=0.046, pad=0.04)
    cbar.ax.yaxis.set_tick_params(color="#CBD5E1")
    plt.setp(plt.getp(cbar.ax.axes, "yticklabels"), color="#CBD5E1")

    fig.savefig(out_path, facecolor=fig.get_facecolor())
    plt.close(fig)


# ---------------------------------------------------------------------------
# 7. Chart 5: NEW Author-Reported Claimed Performance Landscape & Fee Audit
# ---------------------------------------------------------------------------

def short_paper_label(r: Dict[str, Any]) -> str:
    custom = {
        "tradingagents": "TradingAgents (2024) [AAPL 3m]",
        "alpha_gpt_23": "Alpha-GPT (2023) [HFT Comp.]",
        "autoalpha_kdd20": "AutoAlpha (2020) [CSI 800, 30 bps]",
        "fundamentals_perpetual_futures_he_22": "Perp Futures Arb (He'22) [BTC Net]",
        "fincon_neurips24": "FinCon (NeurIPS'24) [Portfolio 1]",
        "deep_momentum_networks_19": "Deep Mom. Net (2019) [0→10bps]",
        "finmem": "FinMem (2023) [TSLA]",
        "momentum_transformer_21": "Mom. Transformer (2021) [0→2bps]",
        "passerini_vazquez_alpha_optimal_15": "Passerini-Vázquez (2015) [Synth.]",
        "lora_dt_trading_icaif24": "LoRA-DT (ICAIF'24) [DJIA 30]",
        "cpd_slow_mom_fast_rev_wood_jfds22": "CPD SlowMom-FastRev (2022) [0bps]",
        "quantum_defi_amm_crypto_25": "Quantum DeFi AMM (2025) [BTC]",
        "microsoft_rd_agent_quant": "R&D-Agent-Quant (2025) [CSI300 Net]",
        "btc_whale_synthesizer_22": "BTC Whale Synth. (2022) [BTC Net]",
        "cryptomas_multiagent": "cryptoMAS (2026) [Crypto Net]",
        "finrl": "FinRL (2020) [DJIA 30 TD3]",
        "gu_kelly_xiu_rfs20": "Gu-Kelly-Xiu (RFS'20) [US Eq. Gross]",
        "earnhft_aaai24": "EarnHFT (AAAI'24) [BTCUSDT]",
        "finagent_kdd24": "FinAgent (KDD'24) [ETHUSD]",
        "tra_kdd21": "TRA (KDD'21) [CSI L/S]",
        "bysik_slepaczuk_btc_hourly_tc_26": "Bysik-Ślepaczuk (2026) [BTC 1h Net]",
        "butler_kwon_mv_dfl_23": "Butler-Kwon DFL (2023) [US Eq.]",
        "stockformer_ijcai23": "StockFormer (IJCAI'23) [Crypto]",
        "shu_mulvey_jump_model_24": "Jump Model (Shu'24) [S&P500 Net]",
        "bennett_cucuringu_lead_lag_22": "Lead-Lag Cluster (2022) [US Eq.]",
        "macrohft_kdd24": "MacroHFT (KDD'24) [BTC 1m]",
        "garleanu_pedersen_dynamic_trading_13": "Gârleanu-Pedersen (2013) [Fut. Net]",
    }
    return custom.get(r["id"], f"{r['title'][:28]} ({r['year']})")


def render_claimed_performance_landscape(benchmarks: List[Dict[str, Any]], out_path: Path) -> None:
    setup_mpl_style()
    fig = plt.figure(figsize=(20.5, 11.2), dpi=160)
    gs = fig.add_gridspec(2, 2, width_ratios=[1.28, 1.0], height_ratios=[1.0, 1.1], wspace=0.30, hspace=0.34, left=0.19, right=0.97, top=0.89, bottom=0.09)
    ax_bar = fig.add_subplot(gs[:, 0])
    ax_fee = fig.add_subplot(gs[0, 1])
    ax_scat = fig.add_subplot(gs[1, 1])

    fig.suptitle(
        "Empirical Literature Audit (155 Curated Works) — Author-Reported Sharpe Ratios, Fee Regimes & Risk-Return Landscape",
        fontsize=15.5,
        fontweight="bold",
        y=0.96,
    )
    fig.text(
        0.5,
        0.922,
        "All metrics strictly extracted verbatim from archived PDFs (Author-Reported; NOT apples-to-apples across markets, test periods, or fee models)",
        ha="center",
        fontsize=10.5,
        color="#94A3B8",
    )

    # Panel A: All 27 Standard Annualized Sharpe Claims, colored by whether HEADLINE is Net Realistic / Low Fee / Gross-Zero
    ann = [b for b in benchmarks if b["claimed_sharpe_num"] is not None and b["sharpe_scale"] == "Annualized"]
    ann_sorted = sorted(ann, key=lambda x: float(x["claimed_sharpe_num"]))

    labels = [short_paper_label(r) for r in ann_sorted]
    vals = [float(r["claimed_sharpe_num"]) for r in ann_sorted]

    def fee_color(r: Dict[str, Any]) -> str:
        st = r.get("headline_fee_status", "")
        if "Net of Realistic" in st:
            return "#34D399"  # Emerald: Net Realistic
        if "Net of Low" in st:
            return "#FBBF24"  # Amber: Low <5 bps
        if "Gross Headline" in st:
            return "#FB923C"  # Orange: Gross headline (paper also shows net collapse)
        return "#FB7185"      # Coral: Zero / Unspecified fees

    cols = [fee_color(r) for r in ann_sorted]
    y_pos = np.arange(len(ann_sorted))
    bars = ax_bar.barh(y_pos, vals, color=cols, height=0.68, edgecolor="#0B1120")

    # Overlay Net-of-fee markers for papers whose headline is 0 bps gross but report net collapse!
    for i, r in enumerate(ann_sorted):
        if "Gross Headline" in r.get("headline_fee_status", "") and r.get("net_sharpe_after_fees") is not None:
            net_v = float(r["net_sharpe_after_fees"])
            ax_bar.scatter([net_v], [i], color="#34D399", edgecolor="#0B1120", s=75, zorder=6)
            ax_bar.plot([net_v, vals[i]], [i, i], color="#F8FAFC", linestyle=":", linewidth=1.3, zorder=5)

    # Reference line: Companion OrthoCrypto-50/50 (5.57Y BINANCE_VIP0_REALISTIC SR = 1.96)
    ax_bar.axvline(1.96, color="#38BDF8", linestyle="--", linewidth=1.7, alpha=0.85, zorder=2)
    ax_bar.text(2.08, 1.2, "Companion Benchmark:\nOrthoCrypto-50/50\n(5.57Y VIP0 Net SR = 1.96)", color="#38BDF8", fontsize=8.8, fontweight="bold", va="bottom", bbox=dict(facecolor="#111827", edgecolor="#38BDF8", boxstyle="round,pad=0.35", alpha=0.9))

    ax_bar.set_yticks(y_pos)
    ax_bar.set_yticklabels(labels, fontsize=8.7)
    ax_bar.set_xlim(0, max(vals) * 1.18)
    ax_bar.set_xlabel("Author-Reported Annualized Sharpe Ratio (Higher = Claimed Risk-Adjusted Return)")
    ax_bar.set_title("A) Standard Annualized Sharpe Claims (N = 27 Papers; Colored by Fee Disclosure)", fontweight="bold", pad=10)
    ax_bar.grid(axis="x", linestyle="--", alpha=0.45)

    for b, v, r in zip(bars, vals, ann_sorted):
        extra = ""
        if "Gross Headline" in r.get("headline_fee_status", "") and r.get("net_sharpe_after_fees") is not None:
            extra = f" → {r['net_sharpe_after_fees']:.2f} net"
        ax_bar.text(v + 0.10, b.get_y() + b.get_height() / 2, f"{v:.2f}{extra}", va="center", fontsize=8.4, fontweight="bold", color="#F8FAFC", zorder=7, bbox=dict(facecolor="#111827", edgecolor="none", pad=1.0, alpha=0.85))

    from matplotlib.patches import Patch
    from matplotlib.lines import Line2D
    leg_elems = [
        Patch(facecolor="#34D399", label="Net of Realistic / Explicit Fees"),
        Patch(facecolor="#FBBF24", label="Net of Low Fees (<5 bps)"),
        Patch(facecolor="#FB923C", label="0 bps Gross Headline (Green Dot = Net After Fees)"),
        Patch(facecolor="#FB7185", label="Zero / Unspecified Fees"),
    ]
    ax_bar.legend(handles=leg_elems, loc="lower right", facecolor="#1E293B", edgecolor="#475569", fontsize=8.3)
    ax_bar.text(
        0.01,
        -0.085,
        "* Excluded from linear axis (non-standard Sharpe definitions): Mugel PRR'22 Trajectory SR=15.83 (Eq.8); Shah-Zhang MIT'14 Per-Trade 50d SR=4.10 (Eq.10); CryptoTrade EMNLP'24 Daily Non-Annualized SR=0.23.",
        transform=ax_bar.transAxes,
        fontsize=7.8,
        color="#94A3B8",
    )

    # Panel B: Evaluation Scope & Fee Assumption Breakdown (All 155 + Trading Subset)
    trading_eval = [b for b in benchmarks if b["fee_assumption_category"] != "N/A (Non-Trading)"]
    fee_order = [
        ("Zero / Unspecified Fees", "#FB7185"),
        ("Realistic / Explicit Fees", "#34D399"),
        ("Low / Optimistic Fees (<5 bps)", "#FBBF24"),
    ]
    f_names = [x[0] for x in fee_order]
    f_cols = [x[1] for x in fee_order]
    f_cnts = [sum(1 for b in trading_eval if b["fee_assumption_category"] == k) for k in f_names]

    y2 = np.arange(len(f_names))
    b2 = ax_fee.barh(y2, f_cnts, color=f_cols, height=0.52, edgecolor="#0B1120")
    ax_fee.set_yticks(y2)
    ax_fee.set_yticklabels(["Zero / Unspecified\nFees", "Realistic / Explicit\nFees (>=5 bps)", "Low / Optimistic\nFees (<5 bps)"], fontsize=9.5)
    ax_fee.invert_yaxis()
    ax_fee.set_xlim(0, max(f_cnts) * 1.42)
    ax_fee.set_xlabel(f"Trading & Hedging Studies (N = {len(trading_eval)} of 155; 96 Non-Trading)")
    ax_fee.set_title("B) The Friction Audit: Fee Transparency Across Trading Papers", fontweight="bold", pad=10)
    ax_fee.grid(axis="x", linestyle="--", alpha=0.45)

    for bar, cnt, fname in zip(b2, f_cnts, f_names):
        pct = cnt / max(len(trading_eval), 1) * 100
        # Compute median annualized Sharpe in bucket (using actual net Sharpe for Realistic/Low!)
        if fname == "Zero / Unspecified Fees":
            sr_vals = [float(b["claimed_sharpe_num"]) for b in ann if b["fee_assumption_category"] == fname]
        else:
            sr_vals = [float(b["net_sharpe_after_fees"]) for b in ann if b["fee_assumption_category"] == fname and b["net_sharpe_after_fees"] is not None]
        med_txt = f" | Med SR: {statistics.median(sr_vals):.2f}" if sr_vals else ""
        ax_fee.text(cnt + 0.6, bar.get_y() + bar.get_height() / 2, f"{cnt} ({pct:.0f}%){med_txt}", va="center", fontsize=9.2, fontweight="bold", color="#F8FAFC")

    # Panel C: Risk-Return Scatter (Claimed Return % vs Claimed MDD %, N = papers reporting both)
    both = [b for b in benchmarks if b["claimed_return_pct_num"] is not None and b["claimed_mdd_pct_num"] is not None]
    mkt_colors = {
        "Bitcoin & Crypto-Focused": "#34D399",
        "Multi-Asset (Crypto + Equities + Futures)": "#FBBF24",
        "Equities & General Financial / RL": "#38BDF8",
    }
    for mkt, col in mkt_colors.items():
        sub = [b for b in both if b["target_market"] == mkt]
        if not sub:
            continue
        xs = [float(b["claimed_mdd_pct_num"]) for b in sub]
        ys = [float(b["claimed_return_pct_num"]) for b in sub]
        ax_scat.scatter(xs, ys, s=85, color=col, alpha=0.90, edgecolor="#0B1120", linewidth=1.0, label=mkt.split(" (")[0])

    # Companion benchmark star marker: OrthoCrypto-50/50 (2Y: MDD 9.2%, +61.1% | 5.57Y CAGR 39.4%, MDD 15.8%)
    ax_scat.scatter([15.8], [39.4], marker="*", s=240, color="#F43F5E", edgecolor="#F8FAFC", linewidth=1.0, zorder=8, label="OrthoCrypto-50/50 (5.57Y CAGR)")

    # Label select standout points cleanly without clutter
    label_ids = {
        "cryptomas_multiagent": ("cryptoMAS", (-62, -4)),
        "fincon_neurips24": ("FinCon", (8, 2)),
        "bysik_slepaczuk_btc_hourly_tc_26": ("Bysik BTC 1h", (-58, -14)),
        "finmem": ("FinMem", (8, 4)),
        "lora_dt_trading_icaif24": ("LoRA-DT", (-20, 9)),
        "finagent_kdd24": ("FinAgent ETH", (-80, -4)),
        "gu_kelly_xiu_rfs20": ("Gu-Kelly-Xiu", (-62, 6)),
        "tradingagents": ("TradingAgents", (7, 5)),
        "hkuds_ai_trader": ("AI-Trader CD5", (7, -6)),
        "deep_momentum_networks_19": ("DMN", (8, 4)),
    }
    for b in both:
        if b["id"] in label_ids:
            lbl, offset = label_ids[b["id"]]
            ax_scat.annotate(
                lbl,
                (float(b["claimed_mdd_pct_num"]), float(b["claimed_return_pct_num"])),
                xytext=offset,
                textcoords="offset points",
                fontsize=8.0,
                color="#E2E8F0",
                fontweight="bold",
            )

    ax_scat.axhline(0.0, color="#64748B", linewidth=0.9, linestyle="--", alpha=0.6)
    ax_scat.set_xlabel("Author-Reported Maximum Drawdown — MDD (%) [Lower is Safer]")
    ax_scat.set_ylabel("Author-Reported Return (%) [Mixed Horizons]")
    ax_scat.set_title(f"C) Claimed Return vs. Maximum Drawdown Map (N = {len(both)} Papers Reporting Both)", fontweight="bold", pad=10)
    ax_scat.grid(True, linestyle="--", alpha=0.4)
    ax_scat.legend(loc="upper right", facecolor="#1E293B", edgecolor="#475569", fontsize=8.2)

    fig.savefig(out_path, facecolor=fig.get_facecolor())
    plt.close(fig)


# ---------------------------------------------------------------------------
# 7B. Chart 6: Popularity (Stars & Citations) vs. Claimed Metrics & Fee Rigor
# ---------------------------------------------------------------------------

def render_popularity_vs_claims(benchmarks: List[Dict[str, Any]], out_path: Path) -> Dict[str, Any]:
    setup_mpl_style()
    fig, axes = plt.subplots(2, 2, figsize=(19.8, 11.4), dpi=160)
    fig.subplots_adjust(wspace=0.28, hspace=0.34, left=0.07, right=0.97, top=0.88, bottom=0.08)
    ax1, ax2, ax3, ax4 = axes.flat

    fig.suptitle(
        "Hype vs. Rigor (N = 155) — Popularity (GitHub Stars & Citations) vs. Claimed Sharpe, MDD & Fee Transparency",
        fontsize=15.5,
        fontweight="bold",
        y=0.96,
    )
    fig.text(
        0.5,
        0.922,
        "Empirical relationship between community/academic popularity and author-reported trading claims across archived quantitative finance manuscripts",
        ha="center",
        fontsize=10.3,
        color="#94A3B8",
    )

    ann = [b for b in benchmarks if b["claimed_sharpe_num"] is not None and b["sharpe_scale"] == "Annualized"]
    mdd_all = [b for b in benchmarks if b["claimed_mdd_pct_num"] is not None]
    trad = [b for b in benchmarks if b["fee_assumption_category"] != "N/A (Non-Trading)"]

    def fee_col(b: Dict[str, Any]) -> str:
        c = b["fee_assumption_category"]
        if "Realistic" in c:
            return "#34D399"
        if "Low" in c:
            return "#FBBF24"
        return "#FB7185"

    # Panel A: GitHub Stars (log10) vs Claimed Annualized Sharpe
    s_sr = [b for b in ann if (b.get("github_stars") or 0) > 0]
    xs_s = [math.log10(b["github_stars"]) for b in s_sr]
    ys_s = [float(b["claimed_sharpe_num"]) for b in s_sr]
    rho_ss, r_ss = spearman_corr(xs_s, ys_s), pearson_corr(xs_s, ys_s)
    ax1.scatter(xs_s, ys_s, s=95, c=[fee_col(b) for b in s_sr], edgecolor="#0B1120", linewidth=1.0, zorder=5)
    # Trend line
    m1, b1 = np.polyfit(xs_s, ys_s, 1)
    xl1 = np.linspace(min(xs_s) - 0.15, max(xs_s) + 0.15, 50)
    ax1.plot(xl1, m1 * xl1 + b1, color="#94A3B8", linestyle="--", linewidth=1.3, alpha=0.8)

    star_annots = {
        "tradingagents": ("TradingAgents (122k Stars, 0-fee)", (-160, -14)),
        "microsoft_rd_agent_quant": ("R&D-Agent (15k Stars, Net)", (-145, 9)),
        "finrl": ("FinRL (17k Stars)", (-85, -16)),
        "autoalpha_kdd20": ("AutoAlpha (29 Stars, Net)", (8, 3)),
        "fincon_neurips24": ("FinCon (72 Stars)", (8, -6)),
        "finmem": ("FinMem (972 Stars)", (8, 3)),
        "momentum_transformer_21": ("Mom.Trans (645 Stars, 0bps)", (-162, 6)),
        "macrohft_kdd24": ("MacroHFT (139 Stars)", (8, -4)),
    }
    for b, x, y in zip(s_sr, xs_s, ys_s):
        if b["id"] in star_annots:
            lbl, off = star_annots[b["id"]]
            ax1.annotate(lbl, (x, y), xytext=off, textcoords="offset points", fontsize=8.0, color="#E2E8F0", fontweight="bold")

    ax1.set_xticks([1, 2, 3, 4, 5])
    ax1.set_xticklabels(["10", "100", "1k", "10k", "100k"])
    ax1.set_xlabel("GitHub Stars (Log Scale)")
    ax1.set_ylabel("Claimed Annualized Sharpe Ratio")
    ax1.set_title(f"A) GitHub Hype vs. Claimed Sharpe (n = {len(s_sr)} | Spearman ρ = {rho_ss:+.2f}, r = {r_ss:+.2f})", fontweight="bold", pad=10)
    ax1.grid(True, linestyle="--", alpha=0.4)

    from matplotlib.patches import Patch
    ax1.legend(
        handles=[
            Patch(facecolor="#34D399", label="Realistic / Explicit Fees"),
            Patch(facecolor="#FBBF24", label="Low Fees (<5 bps)"),
            Patch(facecolor="#FB7185", label="Zero / Unspecified Fees"),
        ],
        loc="upper left",
        facecolor="#1E293B",
        edgecolor="#475569",
        fontsize=8.2,
    )

    # Panel B: Academic Citations (log10) vs Claimed Annualized Sharpe
    c_sr = [b for b in ann if (b.get("citations_num") or 0) > 0]
    xs_c = [math.log10(b["citations_num"]) for b in c_sr]
    ys_c = [float(b["claimed_sharpe_num"]) for b in c_sr]
    rho_cs, r_cs = spearman_corr(xs_c, ys_c), pearson_corr(xs_c, ys_c)
    ax2.scatter(xs_c, ys_c, s=95, c=[fee_col(b) for b in c_sr], edgecolor="#0B1120", linewidth=1.0, zorder=5)
    m2, b2 = np.polyfit(xs_c, ys_c, 1)
    xl2 = np.linspace(min(xs_c) - 0.1, max(xs_c) + 0.1, 50)
    ax2.plot(xl2, m2 * xl2 + b2, color="#94A3B8", linestyle="--", linewidth=1.3, alpha=0.8)

    cit_annots = {
        "alpha_gpt_23": ("Alpha-GPT (120 cit, 0-fee)", (8, -4)),
        "autoalpha_kdd20": ("AutoAlpha (180 cit, Net)", (8, 4)),
        "fundamentals_perpetual_futures_he_22": ("Perp Arb (100 cit, Net)", (-110, 8)),
        "deep_momentum_networks_19": ("DMN (400 cit, 0bps)", (8, 2)),
        "gu_kelly_xiu_rfs20": ("Gu-Kelly-Xiu (4k cit)", (-105, 8)),
        "garleanu_pedersen_dynamic_trading_13": ("Gârleanu-Pedersen (1.6k cit, Net)", (-155, 8)),
        "finrl": ("FinRL (500 cit)", (8, -6)),
    }
    for b, x, y in zip(c_sr, xs_c, ys_c):
        if b["id"] in cit_annots:
            lbl, off = cit_annots[b["id"]]
            ax2.annotate(lbl, (x, y), xytext=off, textcoords="offset points", fontsize=8.0, color="#E2E8F0", fontweight="bold")

    ax2.set_xticks([1.7, 2.0, 2.7, 3.0, 3.6])
    ax2.set_xticklabels(["50", "100", "500", "1,000", "4,000"])
    ax2.set_xlabel("Academic Citations (Log Scale)")
    ax2.set_ylabel("Claimed Annualized Sharpe Ratio")
    ax2.set_title(f"B) Academic Citations vs. Claimed Sharpe (n = {len(c_sr)} | Spearman ρ = {rho_cs:+.2f}, r = {r_cs:+.2f})", fontweight="bold", pad=10)
    ax2.grid(True, linestyle="--", alpha=0.4)

    # Panel C: The Realism Law — Citations (log10) vs Claimed MDD (%)
    c_mdd = [b for b in mdd_all if (b.get("citations_num") or 0) > 0]
    xs_m = [math.log10(b["citations_num"]) for b in c_mdd]
    ys_m = [float(b["claimed_mdd_pct_num"]) for b in c_mdd]
    rho_cm, r_cm = spearman_corr(xs_m, ys_m), pearson_corr(xs_m, ys_m)
    ax3.scatter(xs_m, ys_m, s=105, c="#38BDF8", edgecolor="#0B1120", linewidth=1.0, zorder=5)
    m3, b3 = np.polyfit(xs_m, ys_m, 1)
    xl3 = np.linspace(min(xs_m) - 0.1, max(xs_m) + 0.1, 50)
    ax3.plot(xl3, m3 * xl3 + b3, color="#34D399", linestyle="--", linewidth=1.6, alpha=0.9)

    mdd_annots = {
        "gu_kelly_xiu_rfs20": ("Gu-Kelly-Xiu (4k cit | MDD 51.8%)", (-168, -15)),
        "tra_kdd21": ("TRA (150 cit | 23.1%)", (8, 3)),
        "deep_momentum_networks_19": ("DMN (400 cit | 20.9%)", (8, 3)),
        "finrl": ("FinRL (500 cit | 11.5%)", (8, -6)),
        "finagent_kdd24": ("FinAgent (120 cit | 12.7%)", (8, 4)),
        "alpha_gpt_23": ("Alpha-GPT (120 cit | 2.4%)", (8, -11)),
        "fundamentals_perpetual_futures_he_22": ("Perp Arb (100 cit | 2.6%)", (8, 8)),
    }
    for b, x, y in zip(c_mdd, xs_m, ys_m):
        if b["id"] in mdd_annots:
            lbl, off = mdd_annots[b["id"]]
            ax3.annotate(lbl, (x, y), xytext=off, textcoords="offset points", fontsize=8.0, color="#E2E8F0", fontweight="bold")

    ax3.set_xticks([2.0, 2.3, 2.7, 3.0, 3.6])
    ax3.set_xticklabels(["100", "200", "500", "1,000", "4,000"])
    ax3.set_xlabel("Academic Citations (Log Scale)")
    ax3.set_ylabel("Author-Reported Max Drawdown — MDD (%)")
    ax3.set_title(f"C) The Realism Law: Citations vs. Reported MDD (n = {len(c_mdd)} | Pearson r = {r_cm:+.2f}, ρ = {rho_cm:+.2f})", fontweight="bold", pad=10)
    ax3.grid(True, linestyle="--", alpha=0.4)
    ax3.text(
        0.03,
        0.84,
        "Higher-cited landmark studies test multi-decade\nregimes and report honest 20%–52% drawdowns,\nwhereas viral short-window repos report 1%–10%.",
        transform=ax3.transAxes,
        fontsize=8.3,
        color="#CBD5E1",
        bbox=dict(facecolor="#1E293B", edgecolor="#38BDF8", boxstyle="round,pad=0.4", alpha=0.9),
    )

    # Panel D: Fee Rigor Rate (% Realistic Fees) Across Popularity Cohorts
    cohorts = [
        ("High-Star Repos\n(>= 1,000 Stars)", lambda b: (b.get("github_stars") or 0) >= 1000, "#FB7185"),
        ("Mid-Star Repos\n(1–999 Stars)", lambda b: 1 <= (b.get("github_stars") or 0) < 1000, "#FB923C"),
        ("Zero-Star Pure\nAcademic Papers", lambda b: (b.get("github_stars") or 0) == 0, "#34D399"),
        ("High-Citation\n(>= 500 Cit.)", lambda b: (b.get("citations_num") or 0) >= 500, "#38BDF8"),
        ("Mid-Citation\n(50–499 Cit.)", lambda b: 50 <= (b.get("citations_num") or 0) < 500, "#60A5FA"),
        ("Recent / Frontier\n(<50 / Unlisted)", lambda b: (b.get("citations_num") or 0) < 50, "#C084FC"),
    ]
    c_labels, c_fee_pcts, c_cols, c_stats = [], [], [], []
    cohort_export = []
    for name, pred, col in cohorts:
        sub_t = [b for b in trad if pred(b)]
        sub_sr = [b for b in ann if pred(b)]
        sub_mdd = [b for b in mdd_all if pred(b)]
        pct_real = 100.0 * sum(1 for b in sub_t if b["fee_assumption_category"] == "Realistic / Explicit Fees") / max(len(sub_t), 1)
        med_sr = round(statistics.median([float(b["claimed_sharpe_num"]) for b in sub_sr]), 2) if sub_sr else None
        med_mdd = round(statistics.median([float(b["claimed_mdd_pct_num"]) for b in sub_mdd]), 1) if sub_mdd else None
        c_labels.append(name)
        c_fee_pcts.append(pct_real)
        c_cols.append(col)
        c_stats.append(f"{pct_real:.0f}% (n={len(sub_t)}) | Med SR: {med_sr if med_sr is not None else '—'} | MDD: {f'{med_mdd:.1f}%' if med_mdd is not None else '—'}")
        cohort_export.append({
            "cohort": name.replace("\n", " "),
            "trading_studies": len(sub_t),
            "realistic_fee_pct": round(pct_real, 1),
            "median_claimed_sharpe": med_sr,
            "median_claimed_mdd_pct": med_mdd,
        })

    y4 = np.arange(len(c_labels))
    bars4 = ax4.barh(y4, c_fee_pcts, color=c_cols, height=0.58, edgecolor="#0B1120")
    ax4.set_yticks(y4)
    ax4.set_yticklabels(c_labels, fontsize=8.8)
    ax4.invert_yaxis()
    ax4.set_xlim(0, 108)
    ax4.set_xlabel("% of Trading Studies Modeling Realistic Explicit Fees (>= 5 bps)")
    rho_sf = spearman_corr([math.log10((b.get("github_stars") or 0) + 1) for b in trad], [1.0 if b["fee_assumption_category"] == "Realistic / Explicit Fees" else 0.0 for b in trad])
    ax4.set_title(f"D) Fee Rigor by Popularity Cohort (Stars vs Fee Rigor ρ = {rho_sf:+.2f})", fontweight="bold", pad=10)
    ax4.grid(axis="x", linestyle="--", alpha=0.45)
    for b4, v4, st in zip(bars4, c_fee_pcts, c_stats):
        ax4.text(v4 + 1.5, b4.get_y() + b4.get_height() / 2, st, va="center", fontsize=8.0, fontweight="bold", color="#F8FAFC")

    fig.savefig(out_path, facecolor=fig.get_facecolor())
    plt.close(fig)

    # Return structured correlation summary for analytics_summary.json
    rho_mdd_sr = spearman_corr(
        [float(b["claimed_mdd_pct_num"]) for b in ann if b["claimed_mdd_pct_num"] is not None],
        [float(b["claimed_sharpe_num"]) for b in ann if b["claimed_mdd_pct_num"] is not None],
    )
    return {
        "stars_vs_claimed_sharpe": {"n": len(s_sr), "spearman_rho": round(rho_ss, 3), "pearson_r": round(r_ss, 3)},
        "citations_vs_claimed_sharpe": {"n": len(c_sr), "spearman_rho": round(rho_cs, 3), "pearson_r": round(r_cs, 3)},
        "citations_vs_claimed_mdd": {"n": len(c_mdd), "spearman_rho": round(rho_cm, 3), "pearson_r": round(r_cm, 3)},
        "stars_vs_realistic_fee_indicator": {"n": len(trad), "spearman_rho": round(rho_sf, 3)},
        "claimed_mdd_vs_claimed_sharpe": {"n": sum(1 for b in ann if b["claimed_mdd_pct_num"] is not None), "spearman_rho": round(rho_mdd_sr, 3)},
        "cohorts": cohort_export,
    }


# ---------------------------------------------------------------------------
# 7C. Chart 7: Paper Claims vs. Our Real-Friction Recalculated Reality
# ---------------------------------------------------------------------------

def render_claimed_vs_recalculated(recalcs: List[Dict[str, Any]], out_path: Path) -> Dict[str, Any]:
    setup_mpl_style()
    fig = plt.figure(figsize=(20.6, 10.8), dpi=160)
    gs = fig.add_gridspec(2, 2, width_ratios=[1.35, 1.0], height_ratios=[1.0, 1.0], wspace=0.34, hspace=0.36, left=0.22, right=0.97, top=0.88, bottom=0.09)
    ax_sr = fig.add_subplot(gs[:, 0])
    ax_cagr = fig.add_subplot(gs[0, 1])
    ax_mdd = fig.add_subplot(gs[1, 1])

    paired_sr = [r for r in recalcs if r["claimed_sharpe"] is not None and r["recalc_sharpe"] is not None]
    rho_gap = spearman_corr([r["claimed_sharpe"] for r in paired_sr], [r["recalc_sharpe"] for r in paired_sr])
    mean_gap = statistics.mean([r["sharpe_gap"] for r in paired_sr])

    fig.suptitle(
        "Paper Claim vs. Recalculated Reality — Point-in-Time Binance USDT-M Audit (2020–2026, VIP0 Realistic Fees)",
        fontsize=15.5,
        fontweight="bold",
        y=0.96,
    )
    fig.text(
        0.5,
        0.922,
        f"Direct mechanism adaptations tested under zero look-ahead & realistic crypto friction | Claimed vs. Recalculated Sharpe Spearman ρ = {rho_gap:+.3f} (The Execution Inversion)",
        ha="center",
        fontsize=10.3,
        color="#94A3B8",
    )

    # Panel A: Dumbbell Plot — Claimed Sharpe vs Recalculated VIP0 Sharpe (sorted by Recalculated Sharpe)
    sr_rows = sorted(paired_sr, key=lambda x: x["recalc_sharpe"])
    y_pos = np.arange(len(sr_rows))
    short_names = [textwrap.fill(r["paradigm_short"], width=34) for r in sr_rows]

    for i, r in enumerate(sr_rows):
        cl, rc = float(r["claimed_sharpe"]), float(r["recalc_sharpe"])
        line_col = "#34D399" if rc >= cl else "#FB7185"
        ax_sr.plot([cl, rc], [i, i], color=line_col, linewidth=2.6, alpha=0.85, zorder=3)
        ax_sr.scatter([cl], [i], s=115, color="#FBBF24", edgecolor="#0B1120", linewidth=1.1, zorder=5, label="Paper Claimed Sharpe" if i == 0 else "")
        ax_sr.scatter([rc], [i], s=135, marker="D", color="#38BDF8" if rc > 0 else "#F43F5E", edgecolor="#0B1120", linewidth=1.1, zorder=6, label="Recalculated VIP0 Sharpe" if i == 0 else "")
        gap = rc - cl
        g_col = "#34D399" if gap >= 0 else "#FDA4AF"
        x_txt = max(cl, rc) + 0.14
        ax_sr.text(x_txt, i, f"{cl:+.2f} → {rc:+.2f} ({gap:+.2f})", va="center", fontsize=8.5, fontweight="bold", color=g_col)

    ax_sr.axvline(0.0, color="#64748B", linewidth=1.1, linestyle="--", alpha=0.8)
    ax_sr.set_yticks(y_pos)
    ax_sr.set_yticklabels(short_names, fontsize=8.6)
    ax_sr.set_xlim(-1.9, 5.15)
    ax_sr.set_xlabel("Annualized Sharpe Ratio (Yellow Circle = Paper Claim | Diamond = Recalculated VIP0 Reality)")
    ax_sr.set_title(f"A) Sharpe Gap Audit: Paper Claim vs. Recalculated Binance VIP0 (Spearman ρ = {rho_gap:+.2f})", fontweight="bold", pad=10)
    ax_sr.grid(axis="x", linestyle="--", alpha=0.45)
    ax_sr.legend(loc="lower right", facecolor="#1E293B", edgecolor="#475569", fontsize=8.6)

    def clean_bar_lbl(r: Dict[str, Any]) -> str:
        mapping = {
            "Perp Funding Carry — Fast 1h Naive (He et al. / BIS)": "Perp Carry (Fast 1h)",
            "Perp Carry + Mom — Smoothed 4h Swing (XS-CarryMom-MN)": "Perp Carry+Mom (4h)",
            "Deep Momentum / Mom. Transformer / CPD Turning Points": "Deep Mom / CPD",
            "Financial TSFM & iTransformer Dual-Core (Kronos / iTrans.)": "TSFM / iTrans Dual",
            "Tabular Cross-Sectional GBDT / ML (Gu-Kelly-Xiu / LightGBM)": "Tabular XS LightGBM",
            "Sub-Hourly L2 OFI / Microstructure (Cont'14 / Bieganowski'26)": "Sub-Hourly L2 OFI",
            "Minute-Level Crypto Scalping / HFT (MacroHFT / EarnHFT)": "Minute Crypto HFT",
            "Hourly BTC ML + Cost Execution Filter (Bysik & Ślepaczuk'26)": "Hourly BTC Cost Filter",
            "Online Statistical Jump Model Regime Filter (Shu & Mulvey'24)": "Online Jump Model",
            "Convex Multi-Period MPC & Path Signatures (Gârleanu'13 / Boyd'17 / Futter'23)": "Convex MPC + PathSig",
        }
        return mapping.get(r["paradigm_short"], r["paradigm_short"][:22])

    # Panel B: Claimed Annualized Return / ARC vs Recalculated VIP0 CAGR (%)
    ret_rows = [r for r in recalcs if r["claimed_cagr_or_ret_pct"] is not None and r["recalc_cagr_pct"] is not None]
    ret_rows = sorted(ret_rows, key=lambda x: x["recalc_cagr_pct"])
    y_r = np.arange(len(ret_rows))
    r_lbls = [clean_bar_lbl(r) for r in ret_rows]
    h = 0.36
    ax_cagr.barh(y_r + h / 2, [r["claimed_cagr_or_ret_pct"] for r in ret_rows], height=h, color="#FBBF24", alpha=0.88, edgecolor="#0B1120", label="Paper Claimed Return / ARC (%)")
    ax_cagr.barh(y_r - h / 2, [r["recalc_cagr_pct"] for r in ret_rows], height=h, color="#38BDF8", edgecolor="#0B1120", label="Recalculated VIP0 CAGR (%)")
    ax_cagr.axvline(0.0, color="#64748B", linewidth=1.0, linestyle="--")
    ax_cagr.set_yticks(y_r)
    ax_cagr.set_yticklabels(r_lbls, fontsize=8.3)
    ax_cagr.set_xlabel("Annualized Return / CAGR (%)")
    ax_cagr.set_title("B) Claimed Return vs. Recalculated VIP0 CAGR (%)", fontweight="bold", pad=10)
    ax_cagr.grid(axis="x", linestyle="--", alpha=0.45)
    ax_cagr.legend(loc="lower right", facecolor="#1E293B", edgecolor="#475569", fontsize=8.0)

    # Panel C: Claimed MDD vs Recalculated VIP0 MDD (%)
    mdd_rows = [r for r in recalcs if r["claimed_mdd_pct"] is not None and r["recalc_mdd_pct"] is not None]
    mdd_rows = sorted(mdd_rows, key=lambda x: x["recalc_mdd_pct"])
    y_m = np.arange(len(mdd_rows))
    m_lbls = [clean_bar_lbl(r) for r in mdd_rows]
    ax_mdd.barh(y_m + h / 2, [r["claimed_mdd_pct"] for r in mdd_rows], height=h, color="#C084FC", alpha=0.85, edgecolor="#0B1120", label="Paper Claimed MDD (%)")
    ax_mdd.barh(y_m - h / 2, [r["recalc_mdd_pct"] for r in mdd_rows], height=h, color="#FB7185", edgecolor="#0B1120", label="Recalculated VIP0 MDD (%)")
    ax_mdd.set_yticks(y_m)
    ax_mdd.set_yticklabels(m_lbls, fontsize=8.2)
    ax_mdd.set_xlabel("Maximum Drawdown — MDD (%) [Lower is Safer]")
    ax_mdd.set_title("C) Claimed MDD vs. Multi-Cycle Recalculated VIP0 MDD (%)", fontweight="bold", pad=10)
    ax_mdd.grid(axis="x", linestyle="--", alpha=0.45)
    ax_mdd.legend(loc="lower right", facecolor="#1E293B", edgecolor="#475569", fontsize=8.0)

    fig.savefig(out_path, facecolor=fig.get_facecolor())
    plt.close(fig)

    return {
        "n_paradigms_tested": len(recalcs),
        "n_paired_sharpe": len(paired_sr),
        "claimed_vs_recalc_sharpe_spearman_rho": round(rho_gap, 3),
        "mean_sharpe_gap": round(mean_gap, 2),
        "confirmed_or_outperformed_count": sum(1 for r in recalcs if "Confirmed" in r["verdict"]),
        "falsified_count": sum(1 for r in recalcs if "Falsified" in r["verdict"]),
    }


# ---------------------------------------------------------------------------
# 8. Self-Contained Zero-CDN GitHub Pages Interactive Explorer (docs/index.html)
# ---------------------------------------------------------------------------

def build_interactive_html(records: List[Dict[str, Any]], benchmarks: List[Dict[str, Any]], keytexts: List[Dict[str, Any]], out_html: Path) -> None:
    bm_by_id = {b["id"]: b for b in benchmarks}
    payload = []
    for r in records:
        b = bm_by_id.get(r["id"], {})
        payload.append(
            {
                "id": r["id"],
                "title": r["title"],
                "year": r["year"],
                "item_type": r["item_type"],
                "family": r["model_family"],
                "market": r["target_market"],
                "modality": r["data_modality"],
                "tier": r["reputation_tier"],
                "approaches": r["approaches"],
                "summary": r["summary"],
                "findings": r["key_findings"],
                "reputation": r["reputation"],
                "stars": r.get("github_stars") or 0,
                "citations": b.get("citations_num") or 0,
                "paper_url": r.get("paper_url") or "",
                "repo_url": r.get("repo_url") or "",
                "eval_type": b.get("evaluation_type", ""),
                "assets": b.get("primary_assets_tested", ""),
                "freq": b.get("data_frequency", ""),
                "period": b.get("test_period", ""),
                "sharpe_num": b.get("claimed_sharpe_num"),
                "sharpe_scale": b.get("sharpe_scale") or "",
                "sharpe_str": b.get("claimed_sharpe_str") or "",
                "net_sharpe": b.get("net_sharpe_after_fees"),
                "ret_num": b.get("claimed_return_pct_num"),
                "ret_str": b.get("claimed_return_str") or "",
                "mdd_num": b.get("claimed_mdd_pct_num"),
                "mdd_str": b.get("claimed_mdd_str") or "",
                "other_metrics": b.get("other_headline_metrics") or "",
                "fee_cat": b.get("fee_assumption_category") or "",
                "fee_detail": b.get("fee_assumption_detail") or "",
                "metric_context": b.get("metric_context") or "",
                "evidence_page": b.get("evidence_page") or "",
            }
        )

    data_json = json.dumps(payload, ensure_ascii=False)
    kt_json = json.dumps(keytexts[:24], ensure_ascii=False)
    n_sharpe = sum(1 for p in payload if p["sharpe_num"] is not None)
    n_ret = sum(1 for p in payload if p["ret_num"] is not None)
    n_gh = sum(1 for p in payload if p["repo_url"])

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Awesome Quant &amp; Crypto AI Research (155 Papers) — Interactive Benchmark Explorer</title>
  <meta name="description" content="Interactive research explorer and comparative empirical benchmark analyzer for 155 curated academic papers and open-source frameworks in quantitative finance, crypto perpetuals, LOB microstructure, TSFMs, Multi-Agent LLMs, and quantum finance." />
  <style>
    :root {{
      --bg: #0b1120; --card: #111827; --card-alt: #1e293b; --border: #273549;
      --text: #f8fafc; --muted: #94a3b8; --accent: #38bdf8; --green: #34d399;
      --amber: #fbbf24; --coral: #fb7185; --violet: #c084fc;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, sans-serif; background: var(--bg); color: var(--text); line-height: 1.5; padding: 24px 16px 64px; }}
    .wrap {{ max-width: 1320px; margin: 0 auto; display: flex; flex-direction: column; gap: 20px; }}
    .card {{ background: var(--card); border: 1px solid var(--border); border-radius: 14px; padding: 20px; }}
    header.card {{ display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 16px; background: linear-gradient(135deg, #0f172a 0%, #111827 60%, #132238 100%); }}
    h1 {{ font-size: 1.55rem; font-weight: 800; letter-spacing: -0.02em; }}
    .sub {{ font-size: 0.9rem; color: var(--muted); margin-top: 4px; max-width: 780px; }}
    .stats {{ display: flex; flex-wrap: wrap; gap: 10px; }}
    .stat {{ background: var(--card-alt); border: 1px solid var(--border); border-radius: 10px; padding: 8px 14px; text-align: center; min-width: 112px; }}
    .stat b {{ display: block; font-size: 1.15rem; color: var(--accent); }}
    .stat span {{ font-size: 0.72rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.04em; }}
    .banner {{ background: #1e1b2e; border: 1px solid #4c1d95; border-radius: 10px; padding: 12px 16px; font-size: 0.84rem; color: #ddd6fe; }}
    .banner a {{ color: var(--accent); }}
    .section-head {{ display: flex; justify-content: space-between; align-items: center; gap: 12px; margin-bottom: 12px; flex-wrap: wrap; }}
    .section-head h2 {{ font-size: 1rem; font-weight: 700; }}
    .btn {{ background: var(--card-alt); color: var(--text); border: 1px solid var(--border); border-radius: 8px; padding: 6px 12px; font-size: 0.8rem; font-weight: 600; cursor: pointer; }}
    .btn:hover {{ border-color: var(--accent); color: var(--accent); }}
    .cloud {{ display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }}
    .pill {{ background: #162033; color: #e2e8f0; border: 1px solid var(--border); border-radius: 999px; padding: 5px 12px; font-size: 0.78rem; cursor: pointer; transition: 0.15s; }}
    .pill:hover {{ border-color: var(--accent); background: #1d2d47; }}
    .grid-2 {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 18px; }}
    .filters {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 12px; }}
    .field label {{ display: block; font-size: 0.74rem; color: var(--muted); margin-bottom: 4px; font-weight: 600; }}
    .field input, .field select {{ width: 100%; background: var(--bg); color: var(--text); border: 1px solid var(--border); border-radius: 8px; padding: 8px 10px; font-size: 0.84rem; }}
    .bar-row {{ margin-bottom: 9px; }}
    .bar-meta {{ display: flex; justify-content: space-between; font-size: 0.76rem; margin-bottom: 3px; gap: 8px; }}
    .bar-meta span:first-child {{ overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }}
    .bar-track {{ width: 100%; height: 7px; border-radius: 999px; background: var(--card-alt); overflow: hidden; }}
    .bar-fill {{ height: 100%; border-radius: 999px; background: linear-gradient(90deg, #38bdf8, #818cf8); }}
    .records {{ display: flex; flex-direction: column; gap: 12px; }}
    .rec {{ background: #0f172a; border: 1px solid var(--border); border-radius: 12px; padding: 16px; display: flex; flex-direction: column; gap: 8px; }}
    .rec-top {{ display: flex; justify-content: space-between; align-items: flex-start; gap: 12px; flex-wrap: wrap; }}
    .rec-title {{ font-size: 0.98rem; font-weight: 700; color: var(--text); }}
    .rep-badge {{ font-size: 0.75rem; font-weight: 600; background: var(--card-alt); border: 1px solid var(--border); border-radius: 999px; padding: 3px 10px; color: #e2e8f0; }}
    .tags {{ display: flex; flex-wrap: wrap; gap: 6px; }}
    .tag {{ font-size: 0.73rem; padding: 3px 8px; border-radius: 6px; background: var(--card); border: 1px solid var(--border); color: var(--muted); }}
    .tag.metric-sr {{ background: #0d2b24; border-color: #065f46; color: var(--green); font-weight: 700; }}
    .tag.metric-ret {{ background: #10253f; border-color: #1d4ed8; color: #93c5fd; font-weight: 700; }}
    .tag.metric-mdd {{ background: #2c161d; border-color: #881337; color: #fda4af; font-weight: 700; }}
    .tag.fee-real {{ background: #0d2b24; border-color: #047857; color: #6ee7b7; }}
    .tag.fee-low {{ background: #2c230d; border-color: #b45309; color: #fcd34d; }}
    .tag.fee-zero {{ background: #2f1519; border-color: #be123c; color: #fda4af; }}
    .rec p {{ font-size: 0.82rem; color: #cbd5e1; }}
    .rec p strong {{ color: var(--text); }}
    .links {{ display: flex; flex-wrap: wrap; gap: 10px; margin-top: 2px; font-size: 0.78rem; }}
    .links a {{ color: var(--accent); text-decoration: none; font-weight: 600; }}
    .links a:hover {{ text-decoration: underline; }}
    footer {{ text-align: center; font-size: 0.78rem; color: var(--muted); margin-top: 12px; }}
    footer a {{ color: var(--accent); }}
  </style>
</head>
<body>
  <div class="wrap">
    <header class="card">
      <div>
        <h1>Awesome Quant &amp; Crypto AI Research — Interactive Explorer</h1>
        <p class="sub">
          Filter 155 curated academic papers &amp; open-source frameworks by model family, market, reputation tier, fee transparency, and verbatim PDF-verified author-reported Sharpe / Return / MDD claims.
        </p>
      </div>
      <div class="stats">
        <div class="stat"><b>{len(payload)}</b><span>Curated Works</span></div>
        <div class="stat"><b>{n_sharpe}</b><span>Sharpe Claims</span></div>
        <div class="stat"><b>{n_ret}</b><span>Return Claims</span></div>
        <div class="stat"><b>{n_gh}</b><span>GitHub Repos</span></div>
      </div>
    </header>

    <div class="banner">
      <strong>Scientific Integrity Notice:</strong> Performance metrics shown below are <em>verbatim author-reported claims</em> extracted from archived PDFs and are <strong>not apples-to-apples</strong> across markets, test periods, or fee models. Always inspect the Fee Regime badge alongside Sharpe/Return claims. Companion Point-in-Time Binance VIP0 benchmark suite:
      <a href="https://github.com/heardahe/crypto-mesoscale-alpha" target="_blank" rel="noopener">heardahe/crypto-mesoscale-alpha</a> ·
      <a href="https://github.com/heardahe/awesome-quant-crypto-papers/blob/main/docs/COMPARATIVE_LITERATURE_ANALYTICS.md" target="_blank" rel="noopener">Full Comparative Analytics Report</a>
    </div>

    <section class="card">
      <div class="section-head">
        <h2>Interactive Concept Cloud (Click to Filter)</h2>
        <button id="reset-btn" class="btn">Reset All Filters</button>
      </div>
      <div id="keytext-cloud" class="cloud"></div>
    </section>

    <section class="card">
      <div class="filters">
        <div class="field">
          <label for="q">Search Title / Approach / Metric</label>
          <input id="q" type="text" placeholder="e.g., Bitcoin, Sharpe, LOB, MPC, PPO..." />
        </div>
        <div class="field">
          <label for="f-family">Model Family</label>
          <select id="f-family"><option value="">All (11 Families)</option></select>
        </div>
        <div class="field">
          <label for="f-market">Target Market</label>
          <select id="f-market"><option value="">All Markets</option></select>
        </div>
        <div class="field">
          <label for="f-eval">Evaluation Type</label>
          <select id="f-eval"><option value="">All Evaluation Types</option></select>
        </div>
        <div class="field">
          <label for="f-fee">Fee Transparency</label>
          <select id="f-fee"><option value="">All Fee Regimes</option></select>
        </div>
        <div class="field">
          <label for="f-sort">Sort / Claim Filter</label>
          <select id="f-sort">
            <option value="default">Catalog Rank (Impact)</option>
            <option value="sharpe_desc">Highest Claimed Sharpe First (Only With Sharpe)</option>
            <option value="ret_desc">Highest Claimed Return First (Only With Return)</option>
            <option value="stars_desc">Most GitHub Stars First</option>
            <option value="citations_desc">Most Academic Citations First</option>
            <option value="year_desc">Newest Year First</option>
          </select>
        </div>
      </div>
    </section>

    <section class="grid-2">
      <div class="card">
        <div class="section-head"><h2>Model Family Distribution (Filtered)</h2></div>
        <div id="family-bars"></div>
      </div>
      <div class="card">
        <div class="section-head"><h2>Fee Regime &amp; Evaluation Scope (Filtered)</h2></div>
        <div id="fee-bars"></div>
      </div>
    </section>

    <section class="card">
      <div class="section-head">
        <h2>Matching Works (<span id="match-count">0</span>)</h2>
      </div>
      <div id="records-list" class="records"></div>
    </section>

    <footer>
      Curated &amp; Maintained in <a href="https://github.com/heardahe/awesome-quant-crypto-papers" target="_blank" rel="noopener">heardahe/awesome-quant-crypto-papers</a> · Public arXiv/DOI &amp; GitHub Links Only · MIT License
    </footer>
  </div>

  <script>
    const RECORDS = {data_json};
    const KEYTEXTS = {kt_json};

    const qEl = document.getElementById('q');
    const famEl = document.getElementById('f-family');
    const mktEl = document.getElementById('f-market');
    const evalEl = document.getElementById('f-eval');
    const feeEl = document.getElementById('f-fee');
    const sortEl = document.getElementById('f-sort');

    function fillSelect(sel, key) {{
      [...new Set(RECORDS.map(r => r[key]).filter(Boolean))].sort().forEach(v => {{
        const opt = document.createElement('option');
        opt.value = v; opt.textContent = v; sel.appendChild(opt);
      }});
    }}
    fillSelect(famEl, 'family');
    fillSelect(mktEl, 'market');
    fillSelect(evalEl, 'eval_type');
    fillSelect(feeEl, 'fee_cat');

    const cloudEl = document.getElementById('keytext-cloud');
    const maxW = Math.max(...KEYTEXTS.map(k => k.weight));
    KEYTEXTS.forEach(kt => {{
      const b = document.createElement('button');
      b.className = 'pill';
      b.style.fontSize = (0.74 + 0.24 * (kt.weight / maxW)).toFixed(2) + 'rem';
      b.textContent = `${{kt.term}} (${{kt.doc_count}})`;
      b.onclick = () => {{ qEl.value = kt.term.split(' ')[0].replace(/[^A-Za-z0-9-]/g, ''); render(); }};
      cloudEl.appendChild(b);
    }});

    function esc(s) {{
      return String(s || '').replace(/[&<>"']/g, m => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[m]));
    }}

    function renderBars(id, items, key) {{
      const el = document.getElementById(id);
      el.innerHTML = '';
      const cnt = {{}};
      items.forEach(r => {{ const k = r[key] || 'Other'; cnt[k] = (cnt[k] || 0) + 1; }});
      const sorted = Object.entries(cnt).sort((a, b) => b[1] - a[1]);
      const top = sorted.length ? sorted[0][1] : 1;
      sorted.forEach(([label, n]) => {{
        const pct = Math.round((n / Math.max(items.length, 1)) * 100);
        const w = Math.round((n / top) * 100);
        const div = document.createElement('div');
        div.className = 'bar-row';
        div.innerHTML = `<div class="bar-meta"><span>${{esc(label)}}</span><strong>${{n}} (${{pct}}%)</strong></div><div class="bar-track"><div class="bar-fill" style="width:${{w}}%"></div></div>`;
        el.appendChild(div);
      }});
    }}

    function feeClass(cat) {{
      if (cat.includes('Realistic')) return 'fee-real';
      if (cat.includes('Low')) return 'fee-low';
      if (cat.includes('Zero')) return 'fee-zero';
      return '';
    }}

    function render() {{
      const q = qEl.value.trim().toLowerCase();
      const fam = famEl.value, mkt = mktEl.value, ev = evalEl.value, fee = feeEl.value, srt = sortEl.value;

      let list = RECORDS.filter(r => {{
        if (fam && r.family !== fam) return false;
        if (mkt && r.market !== mkt) return false;
        if (ev && r.eval_type !== ev) return false;
        if (fee && r.fee_cat !== fee) return false;
        if (srt === 'sharpe_desc' && r.sharpe_num === null) return false;
        if (srt === 'ret_desc' && r.ret_num === null) return false;
        if (q) {{
          const blob = `${{r.title}} ${{r.approaches}} ${{r.summary}} ${{r.findings}} ${{r.reputation}} ${{r.assets}} ${{r.sharpe_str}} ${{r.ret_str}} ${{r.other_metrics}} ${{r.metric_context}}`.toLowerCase();
          if (!blob.includes(q)) return false;
        }}
        return true;
      }});

      if (srt === 'sharpe_desc') list.sort((a, b) => (b.sharpe_num ?? -999) - (a.sharpe_num ?? -999));
      else if (srt === 'ret_desc') list.sort((a, b) => (b.ret_num ?? -999) - (a.ret_num ?? -999));
      else if (srt === 'stars_desc') list.sort((a, b) => (b.stars || 0) - (a.stars || 0));
      else if (srt === 'citations_desc') list.sort((a, b) => (b.citations || 0) - (a.citations || 0));
      else if (srt === 'year_desc') list.sort((a, b) => (b.year || 0) - (a.year || 0));

      document.getElementById('match-count').textContent = list.length;
      renderBars('family-bars', list, 'family');
      renderBars('fee-bars', list, 'fee_cat');

      const box = document.getElementById('records-list');
      box.innerHTML = '';
      list.forEach(r => {{
        const div = document.createElement('article');
        div.className = 'rec';
        const srBadge = r.sharpe_num !== null ? `<span class="tag metric-sr">Sharpe: ${{r.sharpe_num}} (${{esc(r.sharpe_scale)}})</span>` : '';
        const retBadge = r.ret_num !== null ? `<span class="tag metric-ret">Return: ${{r.ret_num > 0 ? '+' : ''}}${{r.ret_num}}%</span>` : '';
        const mddBadge = r.mdd_num !== null ? `<span class="tag metric-mdd">MDD: ${{r.mdd_num}}%</span>` : '';
        const feeBadge = r.fee_cat ? `<span class="tag ${{feeClass(r.fee_cat)}}">${{esc(r.fee_cat)}}</span>` : '';
        const links = [];
        if (r.paper_url) links.push(`<a href="${{esc(r.paper_url)}}" target="_blank" rel="noopener">Official Paper / arXiv &rarr;</a>`);
        if (r.repo_url) links.push(`<a href="${{esc(r.repo_url)}}" target="_blank" rel="noopener">GitHub Repository &rarr;</a>`);
        div.innerHTML = `
          <div class="rec-top">
            <div class="rec-title">${{esc(r.title)}} <span style="color:var(--muted);font-weight:500;">(${{r.year}})</span></div>
            <span class="rep-badge">${{esc(r.reputation)}}</span>
          </div>
          <div class="tags">
            <span class="tag">${{esc(r.family)}}</span>
            <span class="tag">${{esc(r.market)}}</span>
            <span class="tag">${{esc(r.eval_type)}}</span>
            ${{srBadge}}${{retBadge}}${{mddBadge}}${{feeBadge}}
          </div>
          <p><strong>Approaches:</strong> ${{esc(r.approaches)}}</p>
          ${{r.metric_context ? `<p><strong>Verified Claim (${{esc(r.evidence_page)}}):</strong> ${{esc(r.metric_context)}}</p>` : ''}}
          ${{r.other_metrics ? `<p><strong>Headline Metrics &amp; Setup:</strong> ${{esc(r.other_metrics)}} <em>[${{esc(r.assets)}} · ${{esc(r.freq)}} · ${{esc(r.period)}} · Fees: ${{esc(r.fee_detail)}}]</em></p>` : ''}}
          <div class="links">${{links.join(' · ')}}</div>
        `;
        box.appendChild(div);
      }});
    }}

    [qEl, famEl, mktEl, evalEl, feeEl, sortEl].forEach(el => el.addEventListener(el.tagName === 'INPUT' ? 'input' : 'change', render));
    document.getElementById('reset-btn').onclick = () => {{
      qEl.value = ''; famEl.value = ''; mktEl.value = ''; evalEl.value = ''; feeEl.value = ''; sortEl.value = 'default'; render();
    }};
    render();
  </script>
</body>
</html>
"""
    out_html.parent.mkdir(parents=True, exist_ok=True)
    out_html.write_text(html, encoding="utf-8")


# ---------------------------------------------------------------------------
# 9. Main Entrypoint
# ---------------------------------------------------------------------------

def main() -> int:
    records = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    benchmarks = json.loads(BENCHMARKS_PATH.read_text(encoding="utf-8"))
    recalcs = json.loads(RECALC_PATH.read_text(encoding="utf-8"))
    assert len(records) == len(benchmarks), f"Catalog ({len(records)}) vs benchmarks ({len(benchmarks)}) mismatch"

    tech_counts: Counter = Counter()
    for r in records:
        for t in extract_techniques(r):
            tech_counts[t] += 1

    keytexts = compute_keytexts(records)

    FIG_DIR.mkdir(parents=True, exist_ok=True)
    render_wordcloud(keytexts, FIG_DIR / "01_keytext_wordcloud.png", total_docs=len(records))
    render_model_distribution(records, tech_counts, FIG_DIR / "02_model_families_and_algorithms.png")
    render_reputation_distribution(records, FIG_DIR / "03_reputation_tiers_and_github_leaders.png")
    render_temporal_and_heatmap(records, FIG_DIR / "04_temporal_evolution_and_market_heatmap.png")
    render_claimed_performance_landscape(benchmarks, FIG_DIR / "05_claimed_performance_landscape.png")
    pop_stats = render_popularity_vs_claims(benchmarks, FIG_DIR / "06_popularity_vs_claims_and_rigor.png")
    recalc_stats = render_claimed_vs_recalculated(recalcs, FIG_DIR / "07_claimed_vs_recalculated_reality.png")
    build_interactive_html(records, benchmarks, keytexts, HTML_PATH)

    ann_sr = [b for b in benchmarks if b["claimed_sharpe_num"] is not None and b["sharpe_scale"] == "Annualized"]
    net_sr = [b for b in ann_sr if b.get("net_sharpe_after_fees") is not None]
    zero_sr = [b for b in ann_sr if b["fee_assumption_category"] == "Zero / Unspecified Fees"]

    summary = {
        "total_entries": len(records),
        "paper_links_count": sum(1 for r in records if r.get("paper_url")),
        "github_repos_count": sum(1 for r in records if r.get("repo_url")),
        "item_types": dict(Counter(r["item_type"] for r in records).most_common()),
        "model_families": dict(Counter(r["model_family"] for r in records).most_common()),
        "granular_algorithms": dict(tech_counts.most_common()),
        "target_markets": dict(Counter(r["target_market"] for r in records).most_common()),
        "data_modalities": dict(Counter(r["data_modality"] for r in records).most_common()),
        "reputation_tiers": dict(Counter(r["reputation_tier"] for r in records).most_common()),
        "evaluation_types": dict(Counter(b["evaluation_type"] for b in benchmarks).most_common()),
        "fee_assumptions": dict(Counter(b["fee_assumption_category"] for b in benchmarks).most_common()),
        "claimed_benchmark_stats": {
            "total_sharpe_claims": sum(1 for b in benchmarks if b["claimed_sharpe_num"] is not None),
            "standard_annualized_sharpe_claims": len(ann_sr),
            "non_standard_sharpe_claims": sum(1 for b in benchmarks if b["claimed_sharpe_num"] is not None and b["sharpe_scale"] != "Annualized"),
            "return_pct_claims": sum(1 for b in benchmarks if b["claimed_return_pct_num"] is not None),
            "mdd_pct_claims": sum(1 for b in benchmarks if b["claimed_mdd_pct_num"] is not None),
            "median_net_of_fee_sharpe": round(statistics.median([float(b["net_sharpe_after_fees"]) for b in net_sr]), 2),
            "median_zero_or_unspecified_fee_sharpe": round(statistics.median([float(b["claimed_sharpe_num"]) for b in zero_sr]), 2),
            "max_net_of_fee_sharpe": round(max(float(b["net_sharpe_after_fees"]) for b in net_sr), 2),
            "max_zero_or_unspecified_fee_sharpe": round(max(float(b["claimed_sharpe_num"]) for b in zero_sr), 2),
        },
        "popularity_vs_claims_analytics": pop_stats,
        "claimed_vs_recalculated_analytics": recalc_stats,
        "top_15_keytexts": keytexts[:15],
    }
    SUMMARY_PATH.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"[OK] Built 7 figures, analytics_summary.json, and docs/index.html for N={len(records)} entries.")
    print(json.dumps({"popularity": pop_stats, "recalculated": recalc_stats}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
