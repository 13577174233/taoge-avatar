---
name: taoge-reading-hub
version: "2.0.1"
display_name: "读书系统域"
description: >-
  读书系统域入口（2 包 / 3 卷）：整书蒸馏与四合一笔记、平台书评分析、原子笔记与双链、已读书目蒸馏瓶检索。命中后先开 `members/<包>/PACK.md`，再按其「分卷路由」开卷。
---

# 读书系统域 hub（taoge-reading-hub）

本 hub 只做三件事：认场景 → 指包 → 定纪律。具体判据、律表、模板与脚本在 `members/<包>/PACK.md` 与其 `references/V*.md` 分卷内，本页不得单独作为答案依据。

## 何时用

给一本书做蒸馏、出读书笔记 HTML、拆原子笔记、检索已读书目的观点；查听书线 966 本的判断与金句、按主题检索已蒸馏书目。

## 不负责（转其他 hub）

判断方法（`taoge-cognition-hub`）、消费娱乐（`taoge-consumer-hub`）、内容创作（`taoge-content-hub`）、课程透镜（`taoge-course-lens-hub`）、电商经营（`taoge-ecom-hub`）、教育升学（`taoge-edu-hub`）、健康医疗（`taoge-health-hub`）、人文社科（`taoge-humanities-hub`）、金融投资（`taoge-invest-hub`）、系统治理（`taoge-system-hub`）、职场组织（`taoge-work-hub`）。跨域需求先在本 hub 取本域动作，再转对应 hub，不在此处代答。

## 路由表（2 包 / 3 卷）

| 场景 | 包 | 卷数 | 打开 |
|---|---|---|---|
| 饕哥读书蒸馏瓶（中文显示名「饕哥读书蒸馏瓶」，slug=taoge-distill-bottle） | `taoge-distill-bottle` | 1 | `members/taoge-distill-bottle/PACK.md` |
| 给一本书做整书蒸馏并出四合一笔记、分析豆瓣/小红书/视频号/抖音上对一本书的评价 | `taoge-read-system` | 2 | `members/taoge-read-system/PACK.md` |

## 知识源（本域实际可检索的内容，2026-12-11 口径）

| 源 | 规模 | 入口 | 引用纪律 |
|---|---|---|---|
| 听书线（得到「每天听本书」） | **966 本／11,592 律**，五件齐 | 项目 `04_课程学习/听书线/`；台账 `_TS听书线台账.md` v2.35；体检页 `个人读书系统/听书线966本蒸馏质量体检.html` | **A 234 本**可直接引判断与金句（**前 200 本 200／200 全部在列、B 级已清零**）；**D 732 本**（TS-201 起）为抽取式结构复原，只可检索定位，不得直接引用 |
| 饕哥读书蒸馏瓶 | 987 节／8,125,561 B／v3.10.0 | `members/taoge-distill-bottle/PACK.md` | 638 节已按统一标准重写（决策规则挂 TSL 号、不自循环、场景具体可执行，含金融域、宏观域、企业与战略域、管理与组织域、营销与消费域，其中第 699—798 节＝TS-679—778 共 100 节于 2026-12-14 百节一拍完成）；其余 328 节仍为模板化写法，取「主旨／框架／边界」可用，取「决策规则」须回原笔记核 |
| 图书蒸馏（四合一笔记） | 个人读书系统 5 本 | 项目 `个人读书系统/` | 全文级，可直接引 |

**检索动作**：先按书名／作者／关键词查蒸馏瓶节号 → 未命中则按 TS 号进 `听书线/TS-xxx <书名>/` 取笔记合订本（注意笔记文件名多用短名，用 `find <dir> -name "*｜笔记合订本.md"` 取）→ 仍无则说明缺口，不臆造。**D 级书目只能给线索，不能当结论输出。**

## 执行规则

1. 先 Read `members/<包>/PACK.md`，按其「分卷路由」表打开对应卷；本表只是索引，不得只凭表内一句话作答。
2. 路径一律相对 `members/<包>/`；卷在 `references/V*.md`，原包资料在 `references/<源包slug>/`。
3. 一个需求跨多卷时按 PACK 声明顺序串行；同一文件不并行改写。
4. 交付前用另一条路径回读验证；数字带口径；不把转述当原话，C 级材料不当结论。
5. 正文出现旧 slug（`taoge-xxx` 或 `review-ui-design`）时，按 `../taoge-system-hub/_alias_旧slug索引.md` 解析到「合并包 + 卷」，不按旧目录名去找。
6. 找不到匹配包时，按 `_index.md` 关键词搜；仍无则说明缺口，不臆造流程。

## 版本

v2.0.1（2026-12-11）：本域 3 包合并为 2 包（共 3 卷）。合并做法：原 PACK 正文按卷机械迁移到 `references/V*.md`（去 YAML 头、去 6 类通用样板段、标题降一级），原包 `references/`、`assets/`、`scripts/` 整体迁入对应源包目录；入口 PACK 只装定位、分卷路由、母律、场景配方与边界。所有旧 slug 仍可用，映射见 `../taoge-system-hub/_alias_旧slug索引.md`。

v1.0.0（2026-11-20）由 3 包归并建立本 hub。
