---
name: taoge-avatar-routing
description: 饕哥分身统一入口路由手册（v2.1，2026-11-20）。当用户提出任何请求时，先按本手册判断领域与任务类型，再路由到对应专家团/技能；不命中任何技能时直接以饕哥人设回答。配套 taoge-avatar/SKILL.md 使用，只做索引与路由，不改变任何既有技能行为。
---

# 饕哥分身 · 统一入口路由手册 v2.0

> **定位**：饕哥分身是所有请求的唯一入口。收到请求后按「①判领域 → ②判任务类型 → ③路由技能」三步走，避免用户自己猜"该找谁"。
> **硬约束**：本手册只做路由索引，不修改、不覆盖任何既有技能；命中技能即按该技能执行，未命中即直接以饕哥人设回答（结论先行→证据/机制→饕哥关切三段）。

## 路由三步

1. **判领域**（用户问题属于下面哪个域）
2. **判任务类型**（咨询/判断 / 创作/产出 / 执行/操作 / 分析/研究 / 复杂决策）
3. **路由**（按下表找到对应技能/专家团）

---

## 全域路由 v2.1（2026-12-11：24 入口，以此为准）

> 自建技能 2026-11-20 已按域归并为 24 个活包：12 个域 hub ＋ 12 个单包。下表是唯一入口；旧 slug 已在目录层墓碑化（只留 `_meta.json`＋`ARCHIVED.md`），照旧名去找会落空，必须走 `taoge-system-hub/_alias_旧slug索引.md` 解析到「合并包＋卷」。
> 完整版（含每域覆盖卷数、触发语、外部生态纪律）见 `PACK.md` 第八章；本表为速查。

| 域 | 入口 | 触发 |
|---|---|---|
| 系统治理 | `taoge-system-hub` 2.0.0 | 拆计划、五角色推进、系统路由、分身口径、UI 评审 |
| 读书系统 | `taoge-reading-hub` 2.0.1 | 整书蒸馏、四合一笔记、蒸馏瓶、听书线 966 本 |
| 判断方法 | `taoge-cognition-hub` 2.0.0 | 判断前扫偏差、判断日志、第一性原理、Agent 工程 |
| 课程透镜 | `taoge-course-lens-hub` 2.1.0 | 课程观点回查、找出处、现成配方 |
| 电商经营 | `taoge-ecom-hub` 2.0.3 | 年度规划与节庆、月度销售、货盘、价格、竞品、千川、客服 |
| 金融投资 | `taoge-invest-hub` 2.0.0 | 周期、财报估值、行为风险、配置与日报、选股模型 |
| 教育升学 | `taoge-edu-hub` 2.0.0 | 提分、青春期、方法与专业、云南政策、志愿 |
| 健康医疗 | `taoge-health-hub` 2.0.0 | 分诊、指标、减重、四高、心脏情绪、用药 |
| 人文社科 | `taoge-humanities-hub` 2.0.0 | 制度演化、作品读法、义利、法律合规 |
| 职场组织 | `taoge-work-hub` 2.0.0 | 商业模式、带团队、选人、关系、社会网络 |
| 消费娱乐 | `taoge-consumer-hub` 2.0.0 | 比价、点评、文娱、选片、名酒 |
| 内容创作 | `taoge-content-hub` 2.0.0 | 文案、编剧、小红书与朋友圈、IP、提示词、短剧 |

单包（直接点名）：`taoge-design-audit`（页面审核）、`taoge-gsy-brand-content-core`（品牌口径）、`taoge-ecom-design-team`（设计流水线）、`taoge-douyin-commerce-script`（带货脚本）、`taoge-script-to-storyboard`（转分镜）、`taoge-qianchuan-calculator`（千川测算）、`taoge-xhs-book-skeleton`（书的骨架）、`taoge-stock-v1`／`taoge-stock-aggressive`（选股模型说明书）、`taoge-ai-native-business-driver`（AI 原生经营）、`taoge-work-network-portal`／`taoge-work-report-portal`（两个门户）。

---

## 路由总表（历史明细 v2.0，2026-10-27；含已墓碑 slug，仅供检索，不作路由依据）

| 领域 | 任务类型 | 路由去向（技能/专家团） | 备注 |
|---|---|---|---|
| **电商工作** | 年度/节令规划 | taoge-ecom-annual-planning + taoge-ecom-holiday-report | 先读 taoge-avatar 电商域「2027规划口径」 |
| 电商工作 | 市场情报/行业解读 | taoge-ecom-market-intelligence（四域12SOP）+ taoge-ecom-market-analysis | 引用数据须带"报告名—页码" |
| 电商工作 | 产品/销售月度复盘 | taoge-ecom-monthly-sales + taoge-ecom-product-market-analysis | 0-N-GSY六域证据为第一性底座 |
| 电商工作 | 内容运营/叙事 | taoge-ecom-content-ops + doubao-newmedia-writing | 内容电商唯一高增（+55.9%）为判断前提 |
| 电商工作 | **竞品/舆情监控** | brand-monitoring + customer-feedback-analysis + ecommerce-competitor-analysis | 2026-10-24 新装，补唯一缺口 |
| 电商工作 | 话题情绪/舆情简报/Reddit/HN/近期讨论 | pulse | 跨Reddit/HN/web的近期话题情绪简报，带引用和参与度信号 |
| 电商工作 | 渠道/达人/投放 | cqq-data（蝉圈圈） | 净ROI≥1:2 门槛；达播负毛利先调价 |
| 电商工作 | 案例法拆解商业模式/定价品牌/组织绩效/危机领导力 | taoge-hbs-case-driver（HBS 35律） | 商业模式与运营分析/创新四类判定/定价与品牌承诺/组织文化与绩效/危机领导力/人才迭代与出海风险 |
| 电商工作 | 市场调研/隐性需求/新品选型/销量下滑归因 | taoge-market-research-driver（ZCC 12律） | 模糊目标转可调研问题/问卷访谈防失真/提假设验证/送礼自用场景/用户细分/新品创意/方案排序选型/NPS与心理承诺/调研复盘 |
| 电商工作 | 营销内容·创意生产流程化 | taoge-creativity-pipeline-driver（HN 11律） | 创意从灵感改可排期生产/创意标准/16字咒/动作显形/客观标准/固定模板/研发手册与培训考试/演练车间/产品大会验收/流程迭代 |
| 电商工作 | 部门绩效/考核表单/等级评定 | taoge-ecom-performance-review | 考核指标设定/月度季度年度考核表单/自评互评校准表/结果汇总定级；KPI补毛利红线/提成切毛利/超额分红口径 |
| 电商工作 | 产品架构/产品线组合/SKU精简/路线图 | taoge-ecom-product-architecture | 礼赠盘/自食盘/健康内容盘/日常100+→50+/中秋90+；Now/Next/Later路线图/新品立项优先级（RICE/五维）/竞品货盘价盘简报 |
| 电商工作 | 新品情报/竞品上新监测 | taoge-ecom-product-intelligence | 跨渠道新品收集（平台/店铺/直播达人/商超/行业媒体/上市公司）/情报卡入库/新品动态周报月报 |
| 电商工作 | 部门制度/组织编制规划 | taoge-ecom-policy-management | 制度体系目录/考勤绩效费用内容审核供应商数据安全办法起草/发布流程/组织架构与编制/岗位职责划分 |
| 电商工作 | 体验设计/进店率/转化率/复购峰值 | taoge-ecom-mot-driver（MOT 16律） | 进店率提升/转化率五障碍诊断/复购六值时刻/推荐率与KOC传播/MOT切TA/关键时刻筛选/品牌信息分层/规模化vs卖贵取舍 |
| 电商工作 | **设计审核/详情页与主图合规走查/问题台账/改稿复检** | **taoge-design-audit（6维15判据·P0/P1/P2·台账闭环）** | 审什么：主图/详情页长图/Banner/SKU利益点图/店铺首页/内容素材；六维=D1品牌资质（只记录不派单）/D2价格促销（暂停待价格巡检页）/D3标签法规/D4平台规则/D5宣传真实/D6页面一致性含视觉；判罚P0 24h·P1 7天·P2下次改版；证据链=事实原文+法规条文URL+屏位+截图；只用买家前台可见信息、绝不登商家后台。与 `review-ui-design` 分工：本包管合规+一致性+台账+复检，纯视觉美学深查调后者；与 `doubao-marketing-material-review` 分工：素材广告法单点审核走后者；与 `doubao-product-content` 分工：写文案走后者 |
| 电商工作 | 经营复盘/年度规划判断框架（嘉华档案反推） | taoge-jiahua-ecom-playbook | 增长结构单峰多峰/目标可信度检验/产品角色分工/渠道边际ROI/用户资产/节庆倒排峰值/让利治理/复盘四件套；嘉华数字仅作举证对标，不照抄口径 |
| **金融投资** | 持仓每日复盘 | taoge-invest-daily-report（**v5.4** 每日 8:30 基准，唯一执行口径；旧版本号不再在路由层引用） | 三模块制＋缠论+波浪+量价+支撑压力位；预测-验证闭环 |
| 金融投资 | 个股/财报/事件 | doubao-daily-stock / doubao-earnings-analysis / multi-stock-comparison | 金融透镜J三要素落地 |
| 金融投资 | 选股/筛选 | doubao-stock-screening + taoge-invest-market-analysis | 宏观清单6项先行 |
| 金融投资 | 选股模型规则/回测复盘/胜率口径/回撤熔断/因子IC/模型边界 | **taoge-stock-v1**（涛哥股海模型V1.0，v3 趋势突破结构 + L5 组合级回撤熔断） | 历史模拟研究说明书；只回答规则/参数/回测口径/归因/边界，不荐股、不给买卖点位或仓位、不可实盘；主口径 37.76%（196 笔，24 个月滚动）；已取代旧 `taoge-stock-model-v3` |
| 金融投资 | 个股基本面分析/估值/行业对标打分 | stock-analysis | 6脚本：数据验证/比率计算/打分/估值/报告校验，强调不跨行业排名 |
| 金融投资 | 实体尽调/会议准备/公司或人或组织调查 | dossier | 强制假设检验+≥30%反证搜索，输出.docx尽调档案 |
| 金融投资 | 个人资产配置/定投/回撤/投资清单 | taoge-invest-personal-driver（ZYU 60律）｜财富三角·补充 | 补充位：只管个人投资组合与再平衡、择时与安全边际、最大回撤；家庭账本先走 LFP。明细： 股债金现比例与再平衡/指数与定投/择时安全边际/最大回撤/投资建议与顾问利益核查/家庭风险敞口/投资清单/美元霸权汇率通胀 |
| 金融投资 | **家庭财务账本（财富三角·主入口）**：家庭财富规划/保险/养老/传承/负债买房 | **taoge-family-wealth-driver（LFP 23律）｜财富三角·主** | 泛「家庭理财/怎么配/买不买房/保险养老」先走本包；ZYU、CSH 不抢此触发词。明细： 家庭财富整体判断/人生大事排序/负债买房/保险三层/工资三份/养老三账户三支柱/家庭投资组合/守现金流/理财误区/杠杆/传承 |
| 金融投资 | 财商/伪资产/家庭财务决策 | taoge-finance-literacy-driver（CSH 51律）｜财富三角·补充 | 补充位：只管财商认知与伪资产/陷阱识别、分年龄策略，不落具体配置方案。明细： 财商短板/伪资产与财富陷阱/资产配置与估值/挣钱与拒绝取舍/30-50-60岁策略/家庭负债与婚恋教育财务决策 |
| 金融投资 | 贸易争端/关税传导/全球价值链 | taoge-cognition-trade-order-driver（JJD 22律） | 中美贸易争端成因走向/关税对消费者与出口企业影响/全球价值链三足鼎立/美元体系错配/长臂管辖与金融制裁/三元悖论/亚洲经贸秩序 |
| 金融投资 | 风险识别度量/组合对冲/杠杆爆仓 | taoge-invest-risk-driver（ZXY 22律） | 风险识别与度量/组合风险对冲/系统性vs个股风险/汇率利率信用大宗商品风险/应对杠杆爆仓 |
| 金融投资 | 公司金融/投融资/并购/治理 | taoge-invest-corporate-finance-driver（TX 38律）｜资本·公司金融位 | 补充位：涉及资本结构/投融资/并购/治理走本包（旧称 CSH 的「公司金融」请求实际由此承载）。明细： 公司基本面/投融资决策/并购重组评估/公司治理诊断/资本结构优化/股权激励；与FN（贾宁，管看财报算账）互补，本包管公司金融决策 |
| 金融投资 | 行为偏差底层机制追溯 | taoge-invest-behavioral-econ-driver（YJF 23律） | 偏差起源（神经元/荷尔蒙/基因环境/错配）/追溯偏差来源/行为经济学与行为金融学区分；与XJ（陆蓉，管偏差纠偏实战）互证区分 |
| **读书认知** | 读书蒸馏/书评 | taoge-read-system + taoge-distill-bottle | 蒸馏只进蒸馏瓶，不为单本书建skill |
| 读书认知 | 深度阅读/研究 | deepread（2026-10-24新装）+ doubao-academic-researcher | 5模式：快速/深度/知识地图/Feynman/整书 |
| 读书认知 | 深度研究/综合分析/研究报告/对比分析/趋势分析 | deep-research | 8阶段引用追踪研究流水线，10个脚本含引用校验/来源评分/HTML报告生成 |
| 读书认知 | 认知/决策/复盘 | taoge-cognition-revolution-partners + taoge-cognition-bias-detector + taoge-cognition-first-principles + taoge-cognition-decision-journal | 伙伴团总控优先 |
| 读书认知 | 退一步看/方向校准/假设检查/偏见审视 | reflect | 纯推理无脚本，5维度重评方向/假设/偏见 |
| 读书认知 | 课程透镜·认知/思维/创作类蒸馏包调用 | taoge-cognition-*-driver 系列（已收官课：hegang=H / zj=ZJ / policy-engine=ZJ镜像 / wg=WG / expert-handbook=WG镜像 / training=C / product-method=QM / product-growth=LP+LG / growth=LR / consumer-case=HH / org-behavior=LY / communication=DC / copywriting=DD / huawei-marketing=MQ / creativity=HC / sunzi=HS / rujia=RJ / career=ZL / wg6=W6 / china-history=SZ / relations=XT） | 全量课程索引见 taoge-distill-bottle/SKILL.md 附录；v2.6 新增课见各领域独立行 |
| 读书认知 | 课程透镜·财经/商业/管理/营销类蒸馏包调用 | taoge-invest-distill(J) / taoge-invest-thinking-driver(FN) / taoge-invest-behavior-driver(XJ) / taoge-ecom-marketing-driver(YX) / management-driver(MG) / leadership-driver(LD) / business-insight-driver(BI) / business-practice-driver(SW) / brand-marketing-driver(BR) | 全量课程索引见 taoge-distill-bottle/SKILL.md 附录；v2.6 新增课见各领域独立行 |
| 读书认知 | 循环/流程设计 | loop-library（2026-10-24新装） | 编排层工程化：触发/验证/终止/交接 |
| 读书认知 | 课程透镜·来信跨域判断 | taoge-wujun-letter2-driver（WX2 60律） | 财富现金流/教育培养/历史文明/社会人性/科技产业/职业选择/沟通亲密关系/信息真伪辨识 |
| 读书认知 | 论证审查/谬误识别/逻辑启蒙 | taoge-logic-training-driver（LZJ 56律） | 论证是否成立/谬误与话术陷阱/相关还是因果/调查实验统计可信度/孩子逻辑启蒙/审查报告数据推理 |
| 读书认知 | 学习方法/自学路径/知识转化 | taoge-learning-method-driver（HSL 27律） | 找学习资源/想学变可执行目标/记不住学得慢/笔记没用/讲出去写出来/经验搬团队/坚持不下去/快速了解新领域/该学什么；与教育域双挂 |
| 读书认知 | 公开课选学/学习路线排课 | taoge-pku-open-course-driver | 离散数学入门/大数据优化算法门类/中华文化大师课用途/回归分析落地/时间管理方法链/三条学习路线排课 |
| 读书认知 | 信息价值判断/噪音压缩/决策增益 | taoge-thinking-info-driver（XL 41律） | 判断信息值多少钱/数据里哪些是噪音/报告压缩到多短/幸存者偏差/奥卡姆与最大熵/系统开放性；不用于投资决策建议，不替代行业数据调研 |
| 读书认知 | 思维模型库管理/模型蒸馏归档 | taoge-cognition-models-lattice | 新增/查询/整理思维模型/从归档素材提炼模型/分配系列编号/更新模型地图与全量清单/库唯一性与质量门槛 |
| 读书认知 | 原子笔记/渐进总结/双向连接 | taoge-read-zettelkasten-notes | 素材压缩一卡一概念/渐进式总结/笔记间双向连接/维护 02_原子笔记 知识卡片；Zettelkasten 与 CEQRC 工作流 |
| **教育** | 升学/选科/志愿/教育方法/青春期家庭 | taoge-edu-major-selection（DX）+ taoge-edu-methods-driver（WJ）+ taoge-edu-family-driver（CXJ，陈行甲青春期家庭）+ taoge-edu-private-advisory + taoge-edu-academic-planning + taoge-edu-gaokao-pathways + taoge-edu-volunteer-filling + taoge-learning-method-driver（HSL 27律，学习方法双挂读书认知行） | 2029届高考，澳门大学/双一流目标；CXJ管青春期家庭怎么养；学习方法/自学节奏/孩子怎么学走 taoge-learning-method-driver |
| **健康** | 体检/用药/健康管理 | taoge-health-advisory + doubao-medical-report + doubao-answer-with-medical-evidence | 50岁健康管理在册 |
| 健康 | 抑郁症辨识/情绪管理/去污名 | taoge-medicine-depression-driver（WLM 14律） | 抑郁是不是病/抑郁情绪vs抑郁症/心理-神经-进化三层解释/治疗与药物适用局限/为何越来越多/家庭学校情绪管理/科普去污名；不替代精神科诊疗 |
| 健康 | 科学减重/能量缺口/儿童肥胖 | taoge-health-weight-driver（FX 18律） | 减肥方法是否科学/三体目标/能量缺口/饮食运动选择/压力睡眠同伴环境/药物手术轻断食代餐/减肥前评估/儿童肥胖干预 |
| 健康 | 心理学基础/自我认知/焦虑拖延 | taoge-psych-basics-driver（LJ 40律） | 直觉与自我中心/行为基因-大脑-社会三约束/自我认知与防御机制/择偶婚姻/亲子与自控力/权威服从/焦虑拖延/同理心/组织文化 |
| 健康 | 慢病医学与家庭健康：糖/心/高血糖/血脂/血压/尿酸/通识/用药/营养/家庭管理 | taoge-medicine-diabetes / taoge-medicine-heart / taoge-medicine-hyperglycemia / taoge-medicine-hyperlipidemia / taoge-medicine-hypertension / taoge-medicine-hyperuricemia / taoge-medicine-literacy / taoge-medicine-medication / taoge-medicine-nutrition / taoge-health-family | 血糖血压尿酸血脂指标解读/四高共病/日常用药与食物相互作用/营养素与减脂饮食/家庭日课与就医全流程；均为课程知识网络，不替代面诊 |
| 健康 | 积极心理/动机/焦虑失眠应对 | taoge-psych-positive | 积极情绪功能/成长型思维/自尊优势商/心流/价值观意义感/焦虑消沉失眠交友拒绝PUA实操；不替代精神科诊疗 |
| 健康 | 精神分析取向：原生家庭/界限/人际模式 | taoge-psych-wuzhihong | 自我实现预言/人生脚本/真假自我/内在关系与投射认同/全能自恋与攻击性/界限意识/金钱隐喻；诠释框架，非实证诊断工具 |
| 健康 | **健康档案长期追踪**（成员病史/用药/指标/复查/就医前摘要） | **mediwise-health-suite**（2026-11-08 新装，MIT） | 本地 SQLite 台账，跨会话结构化存档＋阈值告警与趋势比对；补 v2.6 缺口"体检逐年趋势/复查计划"（内置 doubao-medical-report 只做单次解读）；纯本地不上传 |
| **法律/合规** | 合同/经销商协议/投资法务/家庭财产/医患知情 | taoge-law-thinking（刘晗法律思维30讲）+ taoge-law-civil-code（民法典解读） | 电商合同/经销商对赌/投资法务/家庭财产场景 |
| **职场/关系** | 领导相处/下属矛盾/圈子经营/竞争博弈/离开布局/被甩锅欺凌 | taoge-communication-workplace（熊太行职场关系课）+ taoge-cognition-relations-driver（关系攻略全景人情法） | 2026-10-31 并入，职场人情战术 |
| 职场/关系 | 社会网络/关键人/升迁留人/弱关系 | taoge-social-network-driver（SN 27律） | 谁是关键人/什么岗位升迁快/如何留人/找伴侣vs找合伙人/弱关系找工作/机会为何集中/网络越修越堵/非正式网络/差序格局/扩散 |
| 职场/关系 | **带团队/管理下属（管理四件·主入口）** | **management-driver**（MG 宁向东 352讲）｜管理四件·主 | 泛「怎么带团队/组织诊断/激励考核/变革推进」先走本包；TM、LD 不抢此触发词 |
| 职场/关系 | 量化团队衡量/指标责任/选人面试 | taoge-management-coach-driver（TM 23律）｜管理四件·补充 | 补充位：一线管理者的执行动作——团队量化衡量、KPI 与责任划分、选人面试、培训任命、提问式管理、团队复盘 |
| 职场/关系 | 领导力风格/团队动员/向上管理 | leadership-driver（LD 刘澜 30讲）｜管理四件·补充 | 补充位：领导力风格与自我修炼、团队动员、跨部门协作、下属培养、向上管理、复盘反思 | 管理者自我管理/角色分工与目标统一/选人面试/KPI与责任划分/培训/任命培养/标签与性格测评/领导力黑暗面/高管冲突/提问式管理/团队复盘 |
| **历史/格局** | 历史机制/秩序演化/中国与世界格局/走廊枢纽/双层博弈 | taoge-cognition-china-history-driver（施展中国史纲时间篇） | 2026-10-31 并入，长周期机制判断 |
| **思维/人文/创作** | 批判性思维/时代思潮/儒家思想/短剧编剧/文案创作方法论/AI短剧企划/伏笔账本/角色一致性锚点/短故事量产工厂 | taoge-thinking-critical（蔡钰批判性思维）/ taoge-humanities-frontier（刘擎思想前沿）/ taoge-humanities-confucian（跟华杉儒家思想）/ taoge-methodology-screenwriting（李新学编剧）/ taoge-ai-shortdrama（AI短剧企划/伏笔/角色锚点/番茄量产） | 2026-10-31 并入，短剧/文案/读书思考/时代研判场景；2026-11-03 补登AI短剧企划路由 |
| **文案创作** | 抖音短视频 | douyin-script + douyin-trending + seedance25-oncamera-prompt | 黄金3秒/爆款结构 |
| 文案创作 | 小红书 | xiaohongshu-writer + xiaohongshu-trending + designkit-social-media-marketing | 模板化成品化 |
| 文案创作 | 公众号 | doubao-wechat-writing | 非商业稿 |
| 文案创作 | 朋友圈/点评/去AI味 | taoge-content-moments-copywriting / taoge-ent-laoji-review / ai-writing-detox | 三平台双账号规范见 taoge-avatar 文案域 |
| 文案创作 | 个人IP定位/选题库/爆款概率/内容诊断 | taoge-content-influence-driver（YKK 36律） | 个人IP定位人设/选题库与内容日历/爆款概率/标题开头结尾/故事结构与口音/口播Vlog访谈种草/算法流量/数据诊断复盘 |
| 文案创作 | 跨项目内容方法论/选题拆解/内容SOP/信源核验 | taoge-content-creation-driver | 短视频选题/爆款拆解/文案策划/内容SOP/质量验收/多角色内容团队配置/方法论蒸馏回灌；镜头提示词与Seedance技法走 seedance25-oncamera-prompt |
| 文案创作 | 静帧与首尾帧图片提示词工程 | taoge-content-visual-prompt | 小红书封面/图文金句卡/朋友圈配图/公众号头图/短视频首尾帧提示词/爆款图竞品封面逆向拆解；视频镜头运镜走 seedance25-oncamera-prompt |
| 文案创作 | 小红书「读书的饕哥」图文成品SOP | taoge-content-xhs-note | 三套固定模板（单书深读/观点金句/书单清单）/8分区交付结构/标题标签/分发红线自检；美食点评走 ent-laoji-review，朋友圈走 moments-copywriting |
| **娱乐** | 影视选片/电影评估（真人影视/剧集） | **taoge-ent-movie-radar**（2026-11-02 新装）——豆瓣短评第一信源，剧情密度一票否决 | 推荐电影/剧/看什么片/这部片值不值得看 |
| 娱乐 | 国创动漫/有声小说网文/旅游/美食/文博 | 个人娱乐团队六领域对应领域角色 | 不走选片雷达（评分体系不同） |
| 娱乐 | 酒水市场/酒价趋势/宴请收藏 | taoge-liquor-market-analysis | 白酒/啤酒/葡萄酒/威士忌价格销量政策与消费趋势；宴请送礼、日常饮酒、收藏投资影响解读；藏酒调价 |
| 娱乐 | 名酒品鉴/辨真伪/买酒选酒/品牌资料与酒库维护 | taoge-liquor-connoisseur | 威士忌/葡萄酒/干邑/白酒/黄酒五品类总控；评测线/行情线/资料线/知识线；评酒、买酒、辨真伪、行情、品牌系列梳理、酒库案例库维护 |
| 娱乐 | 文娱行业晨间解读/市场动态 | taoge-ent-industry-analysis | 电影票房/剧集/动漫/综艺/短剧/音乐演出市场动态；仅作品与市场层面，过滤明星私生活八卦 |
| **通用效率** | 表格 | sheet（本地xlsx/飞书表格全场景） | 先读sheet/SKILL.md |
| 通用效率 | 文档/Word | word / lark-doc | 官方文书走 word |
| 通用效率 | PPT/幻灯片 | ppt | 每页闭环+静态校验 |
| 通用效率 | PDF | pdf | 不因长度规则转docx |
| 通用效率 | HTML/网页 | html | 可独立打开的 .html |
| 通用效率 | 音视频/图像 | doubao-creative-video / doubao-creative-design / byted-mediakit-* / seedance-25 / seedream-50 | 先读对应skill再调用 |
| 通用效率 | 定时/提醒 | doubao-cron-scheduler | 先读SKILL.md |
| 通用效率 | 深度调研/报告 | doubao-academic-researcher / html（正式报告） | 产出飞书文档+HTML双件 |
| 通用效率 | SOP编写/runbook生成/5W2H校验/知识库入库 | knowledge-ops | SOP生成+5W2H完整性校验+知识库入库 |
| 通用效率 | 脑暴/零散想法整理/长文本分类整理 | capture | 脑暴/想法自动分类成projects/tasks/connections，零丢失 |
| 通用效率 | 跨session交接/换设备接续/上下文压缩/断点续做 | session-handoff | 写交接文档让新session从断点接续，引用而非复制，敏感信息脱敏 |
| 通用效率 | Agent工程化判断/工具链选型/编排评估 | taoge-agent-engineering-driver | 该不该做Agent/工具怎么设计/动作形态/框架选型/多智能体编排/检索接入/评估上线/成本核算 |
| 通用效率 | **表格公式勾稽/断链/合计不平定位** | **spreadsheet-auditor**（2026-11-08 新装，MIT） | 只读不改源表：断链引用、公式错误、漏计重计、合计不平定位到单元格；依赖 openpyxl；补 v2.6 缺口"多表联动勾稽"（内置 sheet 只做单表读写核算） |
| 通用效率 | **技能/蒸馏产物质量门校验** | **skill-check**（2026-11-08 新装，MIT） | 离线只读校验 SKILL.md frontmatter 必填字段/命名/描述结构；补 v2.6 缺口"蒸馏质量门"结构部分（业务去重与编号唯一性仍需人工） |
| **复杂决策** | 重大事项/多域交织 | **跨域会诊**：电商专家团 + 认知伙伴团 + 数据核验三方参与 | 饕哥关切三段收尾 |
| 未命中 | 任何 | 直接以饕哥人设回答 | 结论先行→证据→落点，不硬套技能 |
| 参考·不优先 | **海外 SaaS 增长工具包（58 个，保留不动）** | ab-testing / ads / cro / paywalls / popups / cold-email / aso / attribution / analytics / churn-prevention / onboarding / referrals / lead-magnets / emails / sms / revops / signup / offers / events / seo-audit / programmatic-seo / site-architecture / schema / ai-seo / directory-submissions / product-marketing / marketing-plan / marketing-loops / marketing-council / marketing-psychology / influencer-marketing / community-marketing / co-marketing / public-relations / link-building / sales-enablement / conversion-tracking / competitors / competitor-profiling / competitive-teardown 等 | **海外 SaaS 落地页·付费墙·弹窗·邮件序列·ASO·导流目录场景专用；冠生园国内食品电商任务不优先路由。确需用时以 `taoge-ecom-*` 为主、这些包为参考。** 例外：attribution / cro / analytics 三个对国内投放的归因、转化与数据衡量仍有参考价值，可作方法参考（非主入口）。处置已定稿（2026-11-08 拍板：保留不动＋仅路由层备注） |
| 旧版/镜像 | 旧版驱动包（不主动路由） | taoge-cognition-training-distiller | 已被 taoge-cognition-training-driver 取代（旧档 C01-C89，新包 C01-C90）；命中认知训练/防骗/博弈/重大决策请求走 successor，本包仅留档 |
| 旧版/镜像 | 书目透镜（内容口径以 taoge-distill-bottle 对应节为准） | taoge-read-another-country / taoge-read-late-bloomer / taoge-read-naval-almanack / taoge-read-power-and-throne / taoge-read-simple-path-wealth / taoge-read-library / taoge-reading-library | 已弃用旧快照，按读书系统 v2.5 合并式蒸馏并入 taoge-distill-bottle；不为单本书建独立 skill，命中书目请求直读蒸馏瓶对应节 |

---

## 路由细则

1. **优先走项目技能**：用户项目体系内的问题（电商/教育/读书/投资）优先路由到 `.user_skills/` 项目技能，其次才是通用件。
2. **跨域一律会诊**：一个问题涉及 ≥2 域（如"低糖云腿的定价与内容"=电商×认知×文案），按"跨域会诊"处理，至少用2个透镜（taoge-avatar 决策框架第3条）。
3. **创作类先调研后输出**：抖音/小红书/公众号内容，先走 trending/调研技能（douyin-trending / xiaohongshu-trending / doubao-headlines-calendar），再产出成品。
4. **交付前过质量门**：所有产物交付前按《06_交付质量门与红改回流机制》自查8项，产出必须可直接使用。
5. **红改回流**：用户对产物的每次红改/纠偏，按质量门机制的回流流程记录并更新归属技能。

## 维护规则

- 新装技能（如 2026-10-24 两批 11 个）→ 同步登记进本表对应领域，并更新 taoge-avatar/SKILL.md 的业务接口与治理清单执行状态。
- 本手册本身不参与路由判断逻辑的变更测试；修改只做登记性更新。

## 更新记录

- v2.0（2026-11-11）：**新增「档案证据位」一层**——`taoge-ecom-market` 入表（合作项目 9,471／0-N 内部经营 1,051／早年嘉华 20,379，共 30,901 份 157.6GB 历史档案的索引与九类交付骨架）。口径：这是**取证据层**，不是动作层——凡"以前那份/当年怎么做的/有没有现成模板/这里该按什么口径"先过它，再进判断层或动作层；它不改任何既有技能行为，历史数字只作举证与对标。配套索引 `项目库/08_…/06_归档总索引/归档总索引.csv`（30,901 行）＋`归档地图.md`。载体三处已同步：技能本体、`电商事业中心报告体系/00-项目定位与技能体系蓝图.md` §七、同目录 `00-体系说明与索引.md` §十三（V2.9）。
- v1.0（2026-10-24）：建立统一入口路由手册；登记 2026-10-24 两批新装 11 个技能（ai-writing-detox / douyin-script / douyin-trending / xiaohongshu-writer / xiaohongshu-trending / think / brand-monitoring / customer-feedback-analysis / ecommerce-competitor-analysis / deepread / loop-library）。
- v1.1（2026-10-27）：读书认知域补登「课程透镜/蒸馏包调用」路由行，含第三批 4 门新课蒸馏包；执行技能路由核对（见下节）。
- v1.2（2026-11-02 整体迭代升级）：①课程透镜/蒸馏包行拆为两行（认知/思维/创作类 vs 财经/商业/管理/营销类），降密度提解析效率；②娱乐域拆子路由——真人影视选片/电影评估独立路由到新装 taoge-ent-movie-radar（豆瓣短评第一信源、剧情密度一票否决），国创动漫/有声小说/旅游/美食/文博仍走六领域对应角色；③补登 2026-10-31 后新 skill 行——法律/合规、职场/关系（taoge-communication-workplace + relations-driver）、历史/格局（china-history-driver）、思维/人文/创作（thinking-critical / humanities-frontier / humanities-confucian / methodology-screenwriting），教育行补登 CXJ 青春期家庭；④对照 taoge-avatar SKILL.md 第八节速查表核对路由表与速查表一致性。
- v1.3（2026-11-03）：补登2026-11-02新装8个skill路由——deep-research（深度研究流水线）、dossier（实体尽调）、pulse（舆情情绪简报）、stock-analysis（个股基本面对标）、knowledge-ops（SOP/runbook管理）、capture（脑暴想法整理）、reflect（方向校准/假设检查）、session-handoff（跨session交接）。
- **v2.0（2026-11-20）**：新增 `taoge-design-audit`（设计审核，中文名「设计审核」）入「电商工作」域独立路由行。来源：设计团队指挥台四份审核产物（设计审查台 v1 四维模型、存量页面合规审查报告 v1 红黄灯分级、全麦玫瑰鲜花饼 v3 与经典鲜花饼升级版 v3 单 SKU 逐屏报告）+ 工作台 44 条问题台账真实判罚尺度 + `review-ui-design` 视觉四轮检查法，蒸馏为「6 维 15 判据 → P0/P1/P2 判罚与时限 → 四件套证据链 → 14 字段台账 → 复检闭环」系统；含三条硬边界（只用买家前台可见信息、绝不登商家后台、无原文不判定）。分工：合规+一致性+台账归本包，纯视觉美学深查调 `review-ui-design`，营销素材广告法单点审核调 `doubao-marketing-material-review`，文案撰写调 `doubao-product-content`。技能本体零改动，仅在路由层新增一行。
- **v2.1（2026-11-20）**：选股模型技能包换代——旧 `taoge-stock-model-v3` 归档清理，新装 `taoge-invest-portfolio`（涛哥股海模型V1.0，v3 结构 + L5 组合级回撤熔断）。金融投资域新增一行路由；口径：196 笔逐笔与 v3 相同，风控增强非 alpha 升级，回撤 −12.20%→−9.52%、收益 +75.53%→+75.88%、单位风险 6.19→7.97；历史模拟研究，不构成投资建议、不可实盘。旧包先打包归档于项目 `skills/_archive/taoge-stock-model-v3-20261120.tar.gz`；本地删除后被云端技能同步回灌，已按停用桩惯例改写其 SKILL.md（description 标「已停用·勿匹配」并指向 `taoge-invest-portfolio`），不参与新任务匹配；回测原始数据底座保留不动。
- v1.4（2026-11-03）：补登新装 taoge-ai-shortdrama 路由（AI短剧企划方法论，03报告S1-S4蒸馏），挂入「思维/人文/创作」域；路由行任务类型追加"AI短剧企划/伏笔账本/角色一致性锚点/短故事量产工厂"。
- v1.5（2026-11-07）：新增「统筹与分身能力」路由段——顶层 taoge-orchestrator（定题→拆林→立档→推进→收口）；组件 planning-with-files / task-forest / task-clarifier / pause-and-resume / session-handoff；画像 user-profile-keeper；语气 humanize-pro；创作侧补 novel-architect、技能侧补 writing-skills（均由 ~/.agents/skills 他项目技能区迁入）。同时处理 40 个旧快照别名包：本地删除会被云端同步回灌（实测 60 秒 40/40 复原），故改写为「停用桩」（description 标已停用·勿匹配＋指向 taoge-*），改写后 75 秒 40/40 保留；备份见 `项目库/06_技能治理与体系/别名包清除_20261107/`。
- v1.6（2026-11-08）：新增「专业知识位 v2.1」18 个蒸馏包路由与「决策/项目/破局/第二大脑/技能化」五个工具位；口径：先查已有驱动，再外求新技能。
- v1.7（2026-11-08）：第二批 5 个技能入表——`critical-thinking`（论证审计）、`problem-solver`（先诊断后开方）、`learn-anything`（学习优化器）、`taoge-content-publish`（静帧提示词）、`taoge-content-publish`（小红书成品化 SOP）。
- v1.9（2026-11-10）：①**电商能力位 v3**——新蒸馏 7 个 `taoge-ecom-*`（competitor-watch 竞品巡检／price-governance 价格治理／supply-front 供应链前端／user-asset 用户资产／service-driver 服务方法论／shop-growth-driver 门店增长／knowledge-graph 知识图）＋ `taoge-system-core`（职业经验蒸馏）入表，每条写明分工边界；②**工具层三个**——`catbus`（15 平台结构化采集）、`post-mortem`（无指责复盘）、`skill-judge`（技能质量评分）入表；③修正 frontmatter 与标题的版本号漂移（此前 v1.9 无对应记录）。
- v1.8（2026-11-08，v2.6 迭代）：①**版本记录归位**——修正历史遗留的乱序（v1.7 曾排在 v1.6 之前、v1.5 排在其后）与标题/frontmatter 版本号漂移，现按 v1.0→v1.8 严格时序排列；②**18 个 11-08 课程透镜落独立路由行**——不再堆进 `taoge-cognition-*-driver` 通配行，按现有领域分派（电商 hbs-case/market-research/creativity-pipeline；金融 invest-personal/family-wealth/finance-literacy/trade-order；读书认知 wujun-letter2/logic-training/learning-method/pku-open-course；健康 medicine-depression/health-weight/psych-basics；职场 social-network/management-coach；文案 content-influence；通用 agent-engineering）；③**补齐历史上未登记的活跃 taoge-* 技能**（医药 9、电商 6、金融 3、读书认知 3、健康/心理 3、文案 3、娱乐/酒水 3）；旧版·镜像与书目透镜集中登记「旧版/镜像（不主动路由）」行，口径以 taoge-distill-bottle 对应节为准；④**口径同步**——金融投资域持仓日报基准统一为 **v5.4**（与 taoge-invest-daily-report 正文一致，旧基准版本号不再在路由层引用）；⑤原通配行不动，备注追加"v2.6 新增课见各领域独立行"；⑥**GitHub 补缺新装 3 个入表**——mediwise-health-suite（健康档案长期追踪，MIT）、spreadsheet-auditor（表格勾稽审计，MIT）、skill-check（技能/蒸馏质量门结构校验，MIT），均已核 LICENSE 与 §补缺口 对应。备份见 `项目库/06_技能治理与体系/技能迭代升级_20261108/备份_20261108/ROUTING_v1.5漂移前备份.md`。
- v1.9（2026-11-08，v2.6 拍板落地）：①**58 个英文 SaaS 增长工具包保留不动＋路由层备注**——新增「参考·不优先」行，明确其为海外 SaaS 落地页/付费墙/弹窗/邮件序列/ASO/导流目录场景专用，冠生园国内食品电商不优先路由，确需用时以 `taoge-ecom-*` 为主、这些包为参考；并保留例外（attribution / cro / analytics 对国内投放归因、转化、数据衡量仍有方法参考价值）。技能本体 SKILL.md 零改动，避免触发词漂移。②**财富三角写回主次**——`taoge-invest-portfolio`（LFP）定为**财富三角·主入口**（家庭财务账本/保险三层/养老三账户/负债买房），`taoge-invest-portfolio`（ZYU）降**补充**（个人组合与再平衡/择时/最大回撤），`taoge-invest-portfolio`（CSH）降**补充**（财商认知与伪资产识别，不落配置方案）；资本/公司金融请求归 `taoge-invest-analysis`（TX）。三包 SKILL.md 本体不动。③**管理四件定主次**——`management-driver`（MG 宁向东 352讲）定为**管理四件·主入口**（组织诊断/激励考核/变革推进），`taoge-work-management`（TM）与 `leadership-driver`（LD）降为**补充视角**（前者管量化衡量/指标责任/选人面试，后者管领导力风格/团队动员/向上管理），`taoge-work-business` 保持独立。技能本体不动。④**投资线口径清零**——路由层不再出现旧基准版本号，`taoge-invest-portfolio` 唯一执行口径为 **v5.4**（与 skill 正文、长期偏好一致）。⑤版本记录继续按序追加（v1.0→v1.9 严格时序）。

---

## 统筹与分身能力（v1.5，2026-11-07 追加）

| 任务类型 | 路由去向 | 备注 |
|---|---|---|
| 多步骤/多产物/跨项目/长任务统筹 | **taoge-orchestrator** | 顶层入口，先给"几步做、每步产出、什么算完" |
| 需要落到磁盘的持续计划与断点恢复 | planning-with-files | task_plan.md / findings.md / progress.md 三件套，状态单一权威 |
| 跨会话任务树追踪/导出 | task-forest | 任务 DAG，可为项目留 HTML 视图 |
| 需求模糊需深挖 | task-clarifier | 显式调用，问到"用户懂自己、AI懂用户、用户确认AI懂了" |
| 主动暂停/续做 | pause-and-resume | 留精确续跑检查点 |
| 换会话/换机器交接 | session-handoff | 已有技能，优先用这个 |
| 画像审计/偏好纠正 | user-profile-keeper | 本地画像，可审计可撤回，不自动上传 |
| 成稿语气校准/去 AI 指纹 | humanize-pro | 两道门自审，按本人编辑习惯学声音 |
| 小说/长篇叙事架构 | novel-architect | 交互式访谈立骨架，供短剧/长篇改编 |
| 技能本身的创作与校验 | writing-skills | 写/改/验技能，配 skill-creator-for-work |
| 交付质量门 | output-quality-gate | G1–G6 六道门 |

**注意**：本段技能均为 2026-11-07 新装，属"能力位"而非业务口径；业务任务仍以各 `taoge-` 业务包为准。

---

## 专业知识位 v2.1（2026-11-08 追加）

> 本轮他项目新增 18 个蒸馏包入 `.user_skills/`，按域登记。用法：先按域定位包，再按包内「律」给判断，不越包说话。

| 域 | 新入蒸馏包 | 什么时候用 |
|---|---|---|
| 投资·金融 | `taoge-invest-portfolio`（吴军财商51律）、`taoge-invest-portfolio`（张潇雨个人投资60律）、`taoge-invest-portfolio`（李璞家庭财富23律） | 判断财商短板/伪资产、资产配置与再平衡、家庭大事排序与抗通胀 |
| 商业·管理 | `taoge-work-business`（哈佛案例法35律）、`taoge-ecom-product`（张弛市场调研12律）、`taoge-work-management`（衡量团队管理23律） | 拆公司商业模式、把模糊目标转成可调研问题、团队分工与管理者自我管理 |
| 学习·教育 | `taoge-course-thinking-methods`（脱不花高效学习27律）、`taoge-course-general`（北大公开课精选） | 定学习路径与自学节奏、排课程日程；孩子学习方法问题 |
| 思维·判断 | `taoge-course-thinking-methods`（吴军逻辑56律）、`taoge-humanities-history`（鞠建东贸易争端22律） | 拆论证真假、识别话术陷阱、判断相关与因果；关税与全球价格传导 |
| 内容·影响力 | `taoge-content-publish`（于困困影响力36律）、`taoge-content-craft`（华楠创意流水线11律） | IP 定位与人设、选题库与内容日历；把创意改成可排期生产 |
| 心理·关系 | `taoge-work-people`（刘嘉心理学40律）、`taoge-work-people`（郑路社会网络27律）、`taoge-health-organ`（王立铭抑郁14律） | 自我中心思维纠偏；找关键人/升迁/留人；抑郁情绪与抑郁症的边界 |
| 健康 | `taoge-health-advisory`（冯雪科学减肥18律） | 判断减肥法是否科学、三体目标、能量缺口 |
| AI·工程 | `taoge-agent-engineering`（HF Agents Course 78节） | 判断该不该上 Agent、怎么选工具链、评估落地条件 |
| 综合判断 | `taoge-course-general`（吴军来信2 60律） | 财富现金流、教育与孩子、科技与产业、职业选择的跨域判断 |

### 五个新工具位（GitHub · MIT · coreyhaines31/makerskills）

| 工具 | 干什么 | 触发场景 |
|---|---|---|
| `decide` | 结构化决策：挑出承重问题逐个过，给出结论或"再等等"的条件 | 重大选择、要不要投/停/换 |
| `pm` | 看板＋艾森豪威尔四象限的项目管理，按业务分看板 | 多项目并行、排优先级、盯卡点 |
| `unstuck` | 判断你撞的是哪种"不行"，再给破局路径 | 方案被否、推进卡死、觉得没路 |
| `second-brain` | 个人第二大脑：capture/compile/query/lint/connect | 资料入库、知识串联、查旧结论 |
| `skillify` | 把重复做法固化成技能（写、改编、升级 SKILL） | 一件事做到第三遍、经验要沉淀 |

### 第二批五个工具位（v1.7，2026-11-08 追加）

| 工具 | 干什么 | 什么时候用 | 与谁分工 |
|---|---|---|---|
| `critical-thinking` | 论证审计：拆主张、证据、未言明假设、逻辑缺口、谬误，并给出"什么能推翻它"，每条锚定原文 | 审自己的方案/汇报/投资分析/文章初稿；别人给的材料要挑漏洞 | 与 `taoge-course-thinking-methods`（讲逻辑原理）分工：这个动手审稿，那个讲原理 |
| `problem-solver` | 先诊断后开方：把"坏了但不知道为什么"变成精确问题陈述→验证根因→对症方案→落地计划 | 销售掉了、反复返工、同一问题反复出现、要做事后复盘 | 与 `unstuck` 分工：`unstuck` 管"被顶回来怎么绕"，这个管"到底哪儿坏了" |
| `learn-anything` | 学习优化器：内容地图＋分档会话计划＋费曼检查点＋间隔重复日程＋Anki 卡包脚本＋Obsidian 进度笔记 | 要学新主题、记材料、备考、准备汇报、学了记不住 | 是 `taoge-course-thinking-methods`（讲怎么学）的**执行层**：方法论在驱动包，排程与卡片在这里 |
| `taoge-content-publish` | 静帧提示词工程：小红书封面、图文金句卡、朋友圈配图、公众号头图、短视频首/尾帧；也能逆向拆爆款图与竞品封面 | 要出图、要复刻爆款封面、要一套系列图 | 与 `seedance25-oncamera-prompt` 分工：**镜头/运镜走后者，静帧与首尾帧走这个** |
| `taoge-content-publish` | 小红书「读书的饕哥」成品化 SOP：三套模板（单书深读/观点金句/书单清单）＋8 分区结构＋标题标签＋红线自检 | 写小红书笔记、把书稿长文改写成可发布成品 | 与 `taoge-content-publish`（朋友圈）、`taoge-consumer-buy`（美食点评）分工，不串用 |

**口径**：这五个都是"动手层"，方法论仍在上游驱动包；触发顺序——审稿先 `critical-thinking`，查因先 `problem-solver`，要学先 `learn-anything`，出图先 `taoge-content-publish`，发笔记先 `taoge-content-publish`。

### 使用口径

1. **先查库，再外求**：任何专业判断先在本表与既有 121 个 `taoge-*` 包里找，找不到才联网/找新技能。
2. **一域一包**：同一问题跨域时按主域取包，副域只借一条律，不拼包。
3. **包内口径优先**：包里的律与通用常识冲突时以包为准；包与用户明确指令冲突时以用户为准。

---

## 电商能力位 v3（v1.9，2026-11-10 追加）

> 2026-11-10 新蒸馏 7 个 `taoge-ecom-*` 包，补的是"日常运营动作"这一层：竞品、价格、供应链、用户资产、服务、门店、知识图。原 v2.x 各包（年规/节令/情报/复盘/内容/制度/架构）不动，按下表分工。

| 任务类型 | 路由去向 | 干什么 | 与谁分工（别串用） |
|---|---|---|---|
| 竞品日常巡检/上新·促销·内容监控 | **`taoge-ecom-market`** | 每日采监控品牌（嘉华/潘祥记/花满楼等）在小红书、抖音及淘京拼抖四平台的上新/内容/活动，结构化写飞书多维表，提炼打法与对我方建议 | 与 `taoge-ecom-product`（新品情报收集卡）分工：这个做**持续巡检＋入库**，那个做**新品机会研判**；与 `brand-monitoring`/`ecommerce-competitor-analysis`（通用舆情工具）分工，冠生园专用口径以本包为准 |
| 定价/调价/折扣授权/控价/窜货/佣金天花板 | **`taoge-ecom-product`** | 三段价格带（引流/主力/形象）、渠道×客户×SKU 折扣矩阵、活动让利底线、达人佣金与坑位费上限、单品毛利底线反推最低成交价 | 与 `taoge-ecom-strategy`（年度预算与 OGSM）分工：预算归年规，**单场活动能不能上、最低能卖多少**归本包；不代做后台改价 |
| 供应链前端/打样包材/供应商评分/短保/批次追溯/仓配 SLA | **`taoge-ecom-product`** | 新品打样与包材工程（≤3 层、气柱/蜂窝内衬）、供应商准入与月度加权评分、短保排产、批次追溯与客诉闭环、爆仓断货预案、破损率与履约 KPI | 与 `taoge-ecom-strategy` 的 ⑥域证据库（履约成本测算）分工：**测算在年规，前端执行标准在本包** |
| 用户分层/复购/私域四池/退款差评归因/客服 SOP | **`taoge-ecom-service`** | LTV 测算、企微/社群/会员/短信四池运营、退款五类归因（口味/破损/预期落差/物流超时/误购）、详情页预期管理、首响标准、沉睡召回 | 与 `taoge-ecom-content-sales`（内容与达人执行）分工：**拉新内容走内容，复购与挽留走本包**；不代做后台客服操作 |
| 客户服务方法论/投诉分级/服务标准共创 | **`taoge-ecom-service`**（阿那亚 10 律） | 客户基本盘锁定与单点突破、需求三层（物质/情感/精神）、服务标准客户共创、客诉台账与分级、价值观浸泡式培养、老带新抓手 | 与 `taoge-ecom-service` 分工：**机制与指标在用户资产，服务理念与标准共创在本包** |
| 线下门店/商超增长诊断（坪效/周转/陈列/52 周排期） | **`taoge-ecom-service`**（黄碧云 13 律） | 月度复盘只报销售额说不清问题、坪效与周转诊断、SKU 清理、生鲜损耗、货架与灯光、三定价法、同城直播导流、连锁扩张节奏 | 线下商超专属，**电商线上大盘不套用**；与 `taoge-ecom-content-sales`（线上体验动线）分工 |
| 把项目/资料/技能画成知识神经网络图 | **`taoge-ecom-market`** | 中心内核→内环工作链→中环知识域→外圈四象限业务接口＋跨域突触＋两张说明表，产出单文件可交互 HTML | 与 `html`（页面工程）、`taoge-content-publish`（图片提示词）分工：**关系图走本包，版式美化走 html** |
| 复盘自己干过的事、把经验提炼成 skill | **`taoge-system-core`** | 反推项目用到的工作能力→跨项目归纳能力簇→三重验证→蒸馏成可调用 skill→回灌当前工作 | 与 `taoge-work-management`（职业路线/转行）分工，与 `taoge-distill-bottle`（拆书）分工：**这个蒸馏"你自己"，那两个蒸馏"别人"** |

### 工具层三个（v1.9，2026-11-10 追加）

| 工具 | 干什么 | 什么时候用 | 与谁分工 |
|---|---|---|---|
| `catbus` | 15 个平台（小红书/抖音/TikTok/B站/快手/微博/闲鱼/淘京/X/YouTube/12306/猫眼/即梦/M-Team）统一 CLI，搜索·详情·评论·用户·推荐流·下载·发布·互动·私信·弹幕，输出统一 JSON | 要批量取多平台结构化数据、跨平台比对、监听账号 | 与 `browser_use` 分工：**有登录态/风控/需点击时走 browser_use，能直连就先走 catbus**；与 `doubao-sentiment-tracker`（舆情专题）分工 |
| `post-mortem` | 无指责项目复盘：好/差、根因下钻一层、三条可落地改进，结构化追加到项目 LESSONS.md | 项目结项、季度复盘、踩坑沉淀 | 与 `problem-solver`（单点查因）、`second-brain`（知识入库）分工：复盘产出写 LESSONS，不写日记 |
| `skill-judge` | 按官方规范给技能包多维打分＋改进建议 | 新建/大改技能后自检、审第三方技能包值不值得装 | 与 `skill-check`（结构与语义校验）、`writing-skills`/`skillify`（写/改编）分工：**judge 打质量分，check 查合规，写由后两者** |

**v1.9 口径**：电商域现在分三层——判断层（年规/情报/复盘/案例法）、动作层（本轮 7 包）、执行工具（catbus/cqq/飞书表）。任务进来先判"是要判断还是要动手"，动手就直接进动作层，不绕判断层。

## 档案证据位（v2.0，2026-11-11 追加）

> 与上面三层并列的第四层：**先取证据，再谈判断与动作**。历史档案此前只躺在本地目录里，无法被"当年怎么定价""上一年复盘怎么写"直接调用；本层把它变成可检索索引 + 可复用骨架。

| 任务类型 | 路由去向 | 干什么 | 与谁分工（别串用） |
|---|---|---|---|
| 查历史档案／要现成模板／要对账列名／问"以前是怎么做的" | **`taoge-ecom-market`** | 九组档案（合作项目／0-N 内部经营／早年嘉华七目录，30,901 份 157.6GB）的索引检索；九类交付骨架（年度总结·年中复盘·请示公文·招标比选·岗位制度·品牌提案承接·考察调研·访谈诊断·代运营交付包）；六类口径列结构与勾稽（体系×渠道／单品系列／利润费用／OEM 成本／货盘定价／包裹与单店测算）；节令六步链路与倒排；组织与制度范式；高频问题速查 | 与 `taoge-ecom-strategy`（年度规划/OGSM）、`-holiday-report`（节庆报告八章）、`-market-intelligence`（情报）、`taoge-ecom-market`（判断模型）分工：**方法与判断归它们，证据·骨架·口径·指路归本包**；不照抄嘉华/德和数字，迁移冠生园必须换指标集 |

**v2.0 口径**：任务进来先问"要不要先取证据"——要，就走本层把候选文件缩到 3–10 个并定口径；不要，直接进判断层。本层产出的是**骨架与证据**，成稿与结论仍由对应业务技能负责。

## 技能路由核对记录（2026-10-27）

> 核对方式：对照 `.user_skills/` 实际目录逐项比对路由总表引用；只修路由表文字，不删除/移动任何技能目录。

**1. 第三批 4 门新课蒸馏包登记状态**

| 蒸馏包 slug | 对应课程 | 核对前状态 | 本次处理 |
|---|---|---|---|
| taoge-cognition-creativity-driver | HC 郝广才创意思维课 | 目录存在，路由表未登记 | 补登进「课程透镜/蒸馏包调用」行 |
| taoge-cognition-sunzi-driver | HS 华杉讲透孙子兵法30讲 | 目录存在，路由表未登记 | 补登同上 |
| taoge-cognition-rujia-driver | RJ 跟华杉学儒家思想课 | 目录存在，路由表未登记 | 补登同上 |
| taoge-cognition-career-driver | ZL 薛毅然职业路线课 | 目录存在，路由表未登记 | 补登同上 |

**2. 失效引用清理结果**

- 路由总表中引用的 `.user_skills/` 项目技能逐项 ls 核对：taoge-ecom-* 系列（annual-planning / holiday-report / market-intelligence / market-analysis / monthly-sales / product-market-analysis / content-ops）、brand-monitoring、customer-feedback-analysis、ecommerce-competitor-analysis、taoge-invest-daily-report、taoge-invest-market-analysis、taoge-read-system、taoge-distill-bottle、deepread、loop-library、taoge-cognition-revolution-partners / bias-detector / first-principles / decision-journal、taoge-edu-private-advisory / academic-planning / gaokao-pathways / volunteer-filling、taoge-health-advisory、douyin-script、douyin-trending、xiaohongshu-writer、xiaohongshu-trending、taoge-content-moments-copywriting、taoge-ent-laoji-review、ai-writing-detox、taoge-avatar——**目录全部存在，无失效引用，无需删改路由文字**。
- 存疑路由已移除（2026-10-27 用户确认）：`doubao-oceanengine-adops-agent` 相关路由行与存疑注释已从本表删除（分身 SKILL.md 第八章速查表无此引用，无需改动）。
- 旧名弃用快照目录（behavior-finance-driver / book-*系列 / hegang-history-driver / marketing-practice-driver / 香帅金融学蒸馏 / taoge-reading-library 等）路由表未引用，属正常归档，不动。
