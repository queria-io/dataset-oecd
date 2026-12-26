"""OECD Data Explorer の SDMX API から、DATAFLOWS に挙げた統計の全期間・全系列を取る。

系列が多すぎる統計は、取る系列を SERIES_KEYS で絞る。

1 件につき構造と値の 2 リクエスト。全体で約 50 リクエストを、INTERVAL_SEC の間を空けて送る。
1 件でも失敗したら例外で止める。公開中のバージョンはそのまま残る。
"""

import csv
import html
import logging
import re
from pathlib import Path

import sdmx_client as sdmx

logger = logging.getLogger("pipelines")

BASE = "https://sdmx.oecd.org/public/rest"
USER_AGENT = "dataset-oecd (+https://github.com/queria-io/dataset-oecd)"
INTERVAL_SEC = 15

# 同じ構造を分けただけの統計（国別など）は入れず、まとめて取れるものを選ぶ
DATAFLOWS = [
    "OECD.SDD.NAD:DSD_NAMAIN1@DF_QNA",  # 四半期国民経済計算
    "OECD.SDD.NAD:DSD_NAMAIN10@DF_TABLE1",  # 年次 GDP
    "OECD.SDD.NAD:DSD_NAMAIN10@DF_TABLE3",  # 年次の雇用と人口
    "OECD.SDD.NAD:DSD_NAMAIN10@DF_TABLE4",  # 購買力平価と為替レート
    "OECD.SDD.NAD:DSD_NASEC10@DF_TABLE11",  # 目的別（COFOG）の一般政府支出
    "OECD.ECO.MAD:DSD_EO@DF_EO",  # 経済見通し（最新号）
    "OECD.SDD.STES:DSD_KEI@DF_KEI",  # 主要な短期経済指標
    "OECD.SDD.STES:DSD_STES@DF_CLI",  # 景気先行指数
    "OECD.SDD.TPS:DSD_PRICES@DF_PRICES_ALL",  # 消費者物価（COICOP 1999）
    "OECD.SDD.TPS:DSD_PRICES_COICOP2018@DF_PRICES_C2018_ALL",  # 消費者物価（COICOP 2018）
    "OECD.SDD.TPS:DSD_LFS@DF_IALFS_UNE_M",  # 月次の失業率
    "OECD.SDD.TPS:DSD_PDB@DF_PDB",  # 生産性
    "OECD.ELS.SAE:DSD_EARNINGS@AV_AN_WAGE",  # 平均年間賃金
    "OECD.ECO.MPD:DSD_AN_HOUSE_PRICES@DF_HOUSE_PRICES",  # 住宅価格
    "OECD.ELS.HD:DSD_SHA@DF_SHA",  # 保健医療支出
    "OECD.ELS.IMD:DSD_MIG@DF_MIG",  # 国際移住
    "OECD.WISE.INE:DSD_WISE_IDD@DF_IDD",  # 所得分布
    "OECD.CTP.TPS:DSD_REV_COMP_OECD@DF_RSOECD",  # 税収
    "OECD.DAF.INV:DSD_FDI@DF_FDI_AGGR_SUMM",  # 対外・対内直接投資
    "OECD.CFE.EDS:DSD_REG_DEMO@DF_DEMO",  # 地域の人口
    "OECD.CFE.EDS:DSD_REG_ECO@DF_ECO",  # 地域の経済
    "OECD.CFE.EDS:DSD_REG_EDU@DF_EDU",  # 地域の教育
    "OECD.ENV.EPI:DSD_AIR_GHG@DF_AIR_GHG",  # 温室効果ガスの排出量
    "OECD.ENV.EPI:DSD_AIR_EMISSIONS@DF_AIR_EMISSIONS",  # 大気汚染物質の排出量
    "OECD.ENV.EPI:DSD_WATER_TREAT@DF_WATER_TREAT",  # 下水処理の接続率
    "OECD.STI.STP:DSD_MSTI@DF_MSTI",  # 研究開発費と研究者（主要科学技術指標）
]

# 統計ごとの SDMX の系列キー。書いていない統計は全系列を取る
SERIES_KEYS = {
    # 一般政府（S13）の合計だけ。国・州・地方・社会保障基金の内訳は取らない
    "OECD.SDD.NAD:DSD_NASEC10@DF_TABLE11": "A..S13..........",
}


def select(flows: list[sdmx.Dataflow], keys: list[str]) -> list[sdmx.Dataflow]:
    """keys の順に選ぶ。OECD の一覧から消えたものがあれば止める。"""
    by_key = {f.key: f for f in flows}
    missing = [k for k in keys if k not in by_key]
    if missing:
        raise ValueError(f"OECD の一覧に無い統計: {missing}")
    return [by_key[k] for k in keys]


def fetch(source: sdmx.Source, flow: sdmx.Dataflow, out: Path) -> None:
    structure = sdmx.structure(source, flow)
    data = out / "data.csv"
    sdmx.download(source, flow, data, key=SERIES_KEYS.get(flow.key, "all"))
    rows = sdmx.convert(data, structure, out, flow)
    data.unlink()
    if rows == 0:
        raise ValueError(f"{flow.key}: 値が 0 行")
    logger.info(f"oecd: {flow.key} {rows} rows")


def plain_text(text: str) -> str:
    """HTML の説明から、タグを外して文字参照（&nbsp; など）を文字に直す。"""
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", text)).split())


def write_dataflows(flows: list[sdmx.Dataflow], path: Path) -> None:
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["dataflow", "version", "name", "description"])
        writer.writerows([w.key, w.version, w.name, plain_text(w.description)] for w in flows)


def run(out: Path, keys: list[str] = DATAFLOWS) -> None:
    source = sdmx.Source(BASE, user_agent=USER_AGENT, interval=INTERVAL_SEC)
    flows = select(sdmx.dataflows(source), keys)
    for i, flow in enumerate(flows):
        fetch(source, flow, out / f"{i:03d}")
    write_dataflows(flows, out / "dataflows.csv")
