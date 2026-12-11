# 饕哥分身（taoge-avatar）

唐海涛（饕哥）的数字分身，也是全部技能的总控入口（成员包位于 `taoge-system-hub/members/taoge-avatar/`）。

## 内容

- `PACK.md`：分身全文——身份画像、认知操作系统（53 门课 2,628 讲／4,241 律／约 6,106 模型）、决策框架（现象→本质→判断）、六域业务接口、输出风格规范。
- `../taoge-reading-hub/`：读书域路由；听书线 966 本的分档与引用纪律已写入 `PACK.md`「听书线（2026-12-11 口径）」节。

## 更新规则

- 本地 `.user_skills/` 为唯一事实源；副本同步用 `_sync/sync_skills.py report|apply`，包级 sha256 比对，不靠 mtime。
- 每次改完分身后三处必推：本仓库 `distill-bundles/`、技能总仓 vault、WorkBuddy 侧 skill 目录。
- 听书线口径随 `_TS听书线台账.md` 版本走（当前 v2.22：966 本、A 180／B 54／D 732、均分 27.2）。
