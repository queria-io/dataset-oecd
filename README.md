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

## 出典と利用条件

- 出典: OECD Data Explorer。引用するときは、`dataflows` の `name` と `source_url`、参照した日を書きます
- 利用条件は [OECD Terms and Conditions](https://www.oecd.org/en/about/terms-conditions.html) に従います。第三者が権利を持つデータには別の条件が付くことがあります
- コードと値は OECD が公表したものを変えずに収録しています
