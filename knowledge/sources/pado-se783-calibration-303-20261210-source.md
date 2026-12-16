---
type: source
title: "⁸⁰Se 783.5 keV 原 20% 合同的 0.303 标量标定盒"
title_original: "Se-783.5 twenty-percent strict performance through calibration budget 0.303"
aliases: [Se 783.5 calibration budget 0.303, PADO wider all-fit calibration]
created: 2026-12-10
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
canonical_source: "Frozen Se-783 original P–ADO point, whole calibration-box refit, wider randomized and deterministic candidates"
year: 2026
citation_key: PADOSe783Calibration30320261210
raw_file: "raw/writing/pado/20261201-research/response-profile-study/calibration-20261210/manifest.json"
raw_sha256: "8b5935a9735f646ab7f63cd10eef8db1bf0007a641820fffdf033da18435030a"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-se783-continuous-frontier-20261209-source, pado-response-profile-se783-20261209-source, pado-se671-open-route-20261210-source]
tags: [pado, mixing-ratio, confidence-set, calibration]
---

# ⁸⁰Se 783.5 keV 原 20% 合同的 0.303 标量标定盒

## Bibliographic Record

Frozen Se-783 original P–ADO point, whole calibration-box refit, wider randomized and deterministic candidates。原件与复算文件见[归档清单](../../raw/writing/pado/20261201-research/response-profile-study/calibration-20261210/manifest.json)，共 19 项。

## Scope and Reading Depth

核对固定角组和原误差下的增益盒，以及确定和随机触发规则各自的精度界。

## Summary

在原 Se 783.5 的实测中心、原误差、原角组及全取向域内，更新观测片段和触发后，确定规则认证 $\lambda=0.302$ 的原相对精度。略带随机触发的规则认证 $\lambda=0.303$，一维覆盖至少 68.271%，严格重复至少 68.29168%。原实验的实际标定盒与真门效应仍需逐项核证。

## Key Results

| ID | 陈述 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SBC-1 | 0.290、0.295、0.299、0.300、0.302 盒各有确定规则，通过原 20% 精度合同和一维覆盖。 | model-result | direct | 档案的 `crop.*`、`expanded-crop.*` 证书及归档说明 |
| SBC-2 | 0.303 的条件标定盒，原点确定报 $[-1.834326172,-1.329013116]$。全域覆盖与严格重复均通过，区间对于闭格内所有拟合中心的宽度约束已重放。 | model-result | direct | `extension-final.303-certificate.json`，`deterministic_original_report` 与 `uniform_strict_repeat_lower` |
| SBC-3 | 0.303 的确定触发覆盖存在未闭合小盒。约 99.95% 触发已认证可行，0.304 的原片段试探仍有未闭合。 | model-result | direct | 归档说明、原裁剪概率和发射域风险证书 |

## Competing Interpretations and Limitations

各向取向与响应标定均在原声明域内遍历。宽度合同使用冻结原 20% 窗，重复生成是原名义物理态及其盒内响应。这里只核验规定的标量误差模型，门条件引起的张量响应变化另有独立证书。原实验未测得各因子的此条件范围。

## Extracted Pages

[回执、七个标定盒与复算命令](../../raw/writing/pado/20261201-research/response-profile-study/calibration-20261210/README.md)
