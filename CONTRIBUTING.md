# ビルドと更新

```bash
git clone https://github.com/queria-io/dataset-shared.git shared  # 更新は git -C shared pull
uv sync
scripts/build.sh
```

取得する統計は `pipelines/oecd.py` の `DATAFLOWS` に書きます。OECD の API に負荷をかけないよう 60 秒に 1 回だけ要求を送るので、20 件の取得に約 45 分かかります。1 件でも失敗すると公開せずに止まります。
