# OECD 統計

[OECD Data Explorer](https://data-explorer.oecd.org/) の統計のうち 25 件を、SDMX API で取得して SQL で集計できるテーブルにしたデータセットです。GDP、物価、失業率、賃金、住宅価格、景気先行指数、経済見通し、保健医療支出、所得分布、税収、地域別の人口・経済・教育、温室効果ガスと大気汚染物質の排出量、研究開発費などを収録しています。

| テーブル | 内容 |
| --- | --- |
| `timeseries.dataflows` | 統計の一覧 |
| `timeseries.dimensions` | 統計ごとの次元 |
| `timeseries.codes` | 次元のコードと名前 |
| `timeseries.series` | 系列の一覧 |
| `timeseries.observations` | 値。`dataflow` と `series_key` で `series` と結合します |

## 使い方

日本の消費者物価指数（月次、総合）:

```sql
SELECT s.series_key, o.period, o.value
FROM oecd.timeseries.series s
JOIN oecd.timeseries.observations o USING (dataflow, series_key)
WHERE s.dataflow = 'OECD.SDD.TPS:DSD_PRICES_COICOP2018@DF_PRICES_C2018_ALL'
  AND s.ref_area = 'JPN' AND s.frequency = 'M'
  AND s.dimensions['UNIT_MEASURE'] = 'IX' AND s.dimensions['EXPENDITURE'] = '_T'
  AND s.dimensions['ADJUSTMENT'] = 'N'
ORDER BY 1, 2;
```

`series` の `country_code` は、国の行だけに ISO 3166-1 の 3 文字コードが入る列です。ほかのデータセットと国で結合するときに使います。

## 読むときの注意

- 国民経済計算（GDP など）は、各国の最新の改定を反映していないことがあります。セネガル・北マケドニア・南アフリカ・インドの GDP は、基準年が古い系列なので、世界銀行の値と約 4〜13% 違います（2023 年）。基準年は、価格を連鎖方式で実質化した系列の `attributes['REF_YEAR_PRICE']` にあります
- オーストラリアの年次の GDP は会計年度（7 月から翌年 6 月）の値で、始まりの年で表します。2023 年は 2023 年 7 月から 2024 年 6 月までです。世界銀行は同じ値を 2024 年としています
- 国民経済計算の人口は、国連や世界銀行の推計と違うことがあります。キプロスは世界銀行の約 7 割です

## 出典と利用条件

- 出典: OECD Data Explorer。引用するときは、`dataflows` の `name` と `source_url`、参照した日を書きます
- 利用条件は [OECD Terms and Conditions](https://www.oecd.org/en/about/terms-conditions.html) に従います。第三者が権利を持つデータには別の条件が付くことがあります
- コードと値は OECD が公表したものを変えずに収録しています
