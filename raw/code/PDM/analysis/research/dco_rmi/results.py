"""Aggregate case-level results and export a linked viewing index."""

import json

import pandas as pd
from figures import figure_name
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter
from run import OUT


def counts(df, keys):
    return (
        df.groupby(keys)
        .agg(
            cases=("n", "size"),
            includes_truth=("contains", "sum"),
            single_interior=("single_interior", "sum"),
            single_interior_hit=("single_interior_hit", "sum"),
            multiple=("multiple", "sum"),
            touches_limit=("edge", "sum"),
            median_abs_angle_error_rad=("angle_error", "median"),
            median_abs_delta_error=("delta_error", "median"),
        )
        .reset_index()
    )


def tables(data, branches):
    data["single_interior"] = (data.n == 1) & ~data.edge
    data["single_interior_hit"] = data.single_interior & data.contains
    data["multiple"] = data.n > 1
    data["angle_error"] = (data.x_peak - data.angle_rad).abs()
    data["delta_error"] = (data.delta_peak - data.delta).abs()
    basic = ["stage", "gate", "s"]
    strata = counts(data, basic + ["order", "injected", "fit", "A", "Ii"])
    strata.to_csv(OUT / "strata.csv", index=False)
    pair = data.query("stage=='same'").merge(
        data.query("stage=='cross'"),
        on=["case_id", "gate"],
        suffixes=("_same", "_cross"),
        validate="one_to_one",
    )
    assert len(pair) == 640 and (pair.injected_same == pair.injected_cross).all()
    assert (pair.fit_same != pair.fit_cross).all() and (
        pair.order_same == pair.order_cross
    ).all()
    pair["branch_count_change"] = pair.n_same != pair.n_cross
    pair["edge_change"] = pair.edge_same != pair.edge_cross
    pair["peak_shift_rad"] = pair.x_peak_cross - pair.x_peak_same
    pair["peak_shift_delta"] = pair.delta_peak_cross - pair.delta_peak_same
    pair = pair[
        [
            "case_id",
            "gate",
            "order_same",
            "injected_same",
            "Ii_same",
            "A_same",
            "s_same",
            "delta_same",
            "abs_dP_same",
            "contains_same",
            "contains_cross",
            "n_same",
            "n_cross",
            "branch_count_change",
            "edge_change",
            "peak_shift_rad",
            "peak_shift_delta",
            "delta_peak_same",
            "delta_peak_cross",
        ]
    ]
    pair.to_csv(OUT / "paired.csv", index=False)
    with pd.ExcelWriter(OUT / "DCO_RMI.xlsx", engine="openpyxl") as writer:
        sheets = {
            "总体": counts(data, basic),
            "门序与角组": counts(data, basic + ["order", "A"]),
            "模型方向": counts(data, basic + ["order", "injected", "fit"]),
            "分组": strata,
            "评估": data,
            "全部分支": branches,
            "交叉变化": pair,
        }
        for label, frame in sheets.items():
            frame.to_excel(writer, sheet_name=label, index=False)
            sheet = writer.sheets[label]
            sheet.freeze_panes = "C2"
            sheet.auto_filter.ref = sheet.dimensions
            sheet.row_dimensions[1].height = 24
            for i, name in enumerate(frame.columns, 1):
                cell = sheet.cell(1, i)
                cell.font = Font(color="FFFFFF", bold=True)
                cell.fill = PatternFill("solid", fgColor="184A65")
                sheet.column_dimensions[get_column_letter(i)].width = max(
                    14, len(name) + 6
                )
                if name in ("response_id", "density_path"):
                    sheet.column_dimensions[get_column_letter(i)].width = 48
                if name == "contains" and label == "评估":
                    for c in sheet[get_column_letter(i)][1:]:
                        if not c.value:
                            c.fill = PatternFill("solid", fgColor="FFDBBF")
    return counts(data, basic)


def gallery(data, stats):
    choices = []
    for _, g in data.groupby(["stage", "order", "injected", "Ii", "A", "s"]):
        row = g.sort_values("delta").iloc[0]
        prefix = f"{row.stage}_Ii{row.Ii:g}_A{row.A}_s{row.s:g}"
        choices.append(
            {
                "stage": row.stage,
                "order": row.order,
                "model": row.injected,
                "Ii": row.Ii,
                "A": int(row.A),
                "s": row.s,
                "first": row.case_id,
                "fit": row.fit,
                "response": figure_name(row.order, row.fit, row.Ii, row.If, row.A),
                "name": figure_name(
                    row.order, row.injected, row.Ii, row.If, row.A, row.s, row.fit
                ),
                "compare": prefix,
            }
        )
    assert len(choices) == 64
    html = """<!doctype html>
<html lang="zh"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>上下游 E2 门 | Profile-RMI 注入反演</title>
<style>
body{font:16px/1.55 "Source Sans 3",sans-serif;max-width:1400px;margin:auto;padding:1rem;color:#152f43}
a{color:#006398} header,nav{display:flex;gap:1rem;align-items:center;flex-wrap:wrap}
header{justify-content:space-between} h1{font-size:1.4rem}label{display:grid;font-size:.85rem}
select{font:inherit;font-size:1rem;padding:.5rem;border:1px solid #a5b9bf;background:white;border-radius:4px}
nav{background:#edf4f6;padding:1rem}img{max-width:100%;max-height:91vh;display:block;margin:auto}
table{border-collapse:collapse;font-size:.9rem}td,th{padding:.45rem;border:1px solid #d3e0e4}
summary{cursor:pointer;font-weight:bold}p{max-width:84ch}details{overflow:auto}
</style>
<header><h1>P-DCO 与 PDCO　上下游 E2 门注入反演</h1>
<a href="DCO_RMI.xlsx">全部评估与分支表</a></header>
<nav id="filters"></nav>
<p id="caption"></p>
<a id="link" target="_blank"><img id="plot" alt="点击查看原始 PNG"></a>
<details><summary>统计口径与汇总</summary>
<p>每一组含 10 个确定中心注入，P 与 R_DCO 各取独立标准差 0.10。上游的取向参考态为 7 或 7.5，下游为 5 或 5.5。s 表示 σ/I_ref。G03 表示剖面前乘以 G(0.3, 0.1)。</p>
<p>RMI 取相对剖面至少为 exp(−1/2) 的全部连通段。single_interior 表示单段且未触及混合角扫描边界，single_interior_hit 还要求包含注入值。多段与触边可以重合。分支下方数字为相对峰高。曲线和区间来自全网格，二维图按网格块保留最大值。观测散点取反演模型的完整网格，按子图峰值归一化，红点和误差棒表示注入观测。点击图片查看原图。</p>
{{stats}}</details>
<script>
const rows={{choices}};
const controls={};
function select(key,title,items) {
  const label=document.createElement('label');
  label.append(title);
  const menu=document.createElement('select');
  for(const [value,name] of items) menu.add(new Option(name,value));
  label.append(menu);
  document.querySelector('nav').append(label);
  controls[key]=menu;
  menu.onchange=update;
}
select('stage','反演',[['same','同模型'],['cross','交叉模型']]);
select('order','E2 门',[['U','上游'],['D','下游']]);
select('model','注入模型',[['P_DCO','P-DCO'],['PDCO','PDCO']]);
select('Ii','目标跃迁',[[5,'5 → 4'],[5.5,'11/2 → 9/2']]);
select('A','角组',[[125,'125/90'],[26,'26/90']]);
select('s','注入 σ/I_ref',[[0.3,'0.3'],[0.6,'0.6']]);
select('kind','图组',[['branches','分支与误差棒'],['scatter','真值与估计值'],['profile','剖面与 s_best'],['likelihood','二维似然'],['obs','观测空间散点图'],['map','参数网格'],['jacobian','Jacobian']]);
select('coord','坐标',[['angle','arctan(δ)'],['delta','δ']]);
function update(){
 const k=controls.kind.value, c=controls.coord.value;
 const row=rows.find(r=>['stage','order','model','Ii','A','s'].every(key=>String(r[key])===controls[key].value));
 const compare=['branches','scatter'].includes(k), grid=['jacobian','map'].includes(k);
 controls.coord.disabled=['obs','map'].includes(k);
 controls.order.disabled=controls.model.disabled=compare;
 controls.s.disabled=grid;
 let path=row.stage+'/'+row.name+'_'+k+'_'+c;
 if(compare) path='compare/'+row.stage+'/'+row.compare+'_'+k+'_'+c;
 if(grid) path='geometry/'+row.response+'_'+(k==='map'?'map':'jacobian_'+c);
 if(k==='obs') path='observations/'+row.stage+'/'+row.name;
 document.getElementById('caption').textContent=compare?'四幅子图按门序分行、注入模型分列。':grid?'反演响应网格　'+row.response:'注入 '+row.model.replace('_','-')+' → 反演 '+row.fit.replace('_','-')+'　首例 '+row.first;
 document.getElementById('link').href=document.getElementById('plot').src='figures/'+path+'.png';
}
update();
</script></html>"""
    html = html.replace("{{choices}}", json.dumps(choices)).replace(
        "{{stats}}", stats.iloc[:, :8].to_html(index=False)
    )
    (OUT / "index.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    data = pd.read_csv(OUT / "summary.csv")
    branches = pd.read_csv(OUT / "branches.csv")
    assert len(data) == 1280 and data.n.sum() == len(branches)
    stats = tables(data, branches)
    print(stats.to_string(index=False))
    gallery(data, stats)
