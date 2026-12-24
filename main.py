"""OECD の統計のデータパイプライン。

1. oecd: SDMX API から統計ごとの構造と値を取り、Parquet にする
2. dbt: dbt ビルド
"""

import logging
import shutil
from pathlib import Path

from dbt.cli.main import dbtRunner

from pipelines import oecd

logging.basicConfig(level=logging.INFO, format="%(message)s")

DATA = Path("data")


def dbt_build():
    dbt = dbtRunner()
    for command in (["deps"], ["build"], ["docs", "generate"]):
        result = dbt.invoke(command)
        if not result.success:
            raise SystemExit(f"dbt {' '.join(command)} failed")


def fetch():
    # 前回だけにあった統計のファイルが混ざらないように、毎回空にしてから取る
    shutil.rmtree(DATA, ignore_errors=True)
    DATA.mkdir()
    oecd.run(DATA)


if __name__ == "__main__":
    fetch()
    dbt_build()
