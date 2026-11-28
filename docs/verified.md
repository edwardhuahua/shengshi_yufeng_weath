# 阶段 1.5 — 三重验证结果

> 验证版本：task-first-v2。合并 5 个 extractor 的 101 条候选（frameworks 21 / principles 20 / cases 18 / counter-examples 18 / glossary 24），按可执行任务聚合为 11 个能力单元。
> V1=来源充分性，V2=可执行性（纸面演练 walkthrough），V3=任务增益。三者全过为 verified。
> 案例(c)与反例(x)作为支持证据并入相关能力的 A1/B 段，术语(g)并入 GLOSSARY。

---

## 聚合映射（候选 → 能力单元）

| 能力 | 合并的候选 ID | 对应任务 |
|---|---|---|
| cap-01 三基石自检 | f01, p01, g01, g02, c14, c09 | task-01 |
| cap-02 三层思维诊断 | f02, p02, g15, x07, x08, c05 | task-02 |
| cap-03 净资产为锚估值 | f03, f04, f06, p04, p05, p08, p09, g03, g18, g19, g20, x13, x16, c03, c06, c10, c13, c16, c17 | task-03 |
| cap-04 三低一高选股 | f05, f07, p06, p07, p17, g04, g05, g24, x15, c04, c04, c18 | task-04 |
| cap-05 道术分离决策 | f08, p12, g14, x02, x03, x05, c01, c08 | task-05 |
| cap-06 攒股记分牌 | f09, f21, p13, g06, g07, g13, x01, x06, x11, x12, x17, x18, c07, c09 | task-06 |
| cap-07 股息管道规划 | f10, f17, p14, g11, g12, c06, c07, c09, c15 | task-07 |
| cap-08 周期逆向操作 | f14, f15, p16, g23, x06, x08, x10, x15, c02, c11, c12 | task-08 |
| cap-09 轮动决策 | f11, f13, f16, f20, p10, p11, p20, g08, g09, g10, c07, c08, c16 | task-09 |
| cap-10 小散能力圈 | f19, p19, g22, x04, x09, x14, x16, c05, c18 | task-10 |
| cap-11 心性自律 | f18, p15, p18, g21, x09, x14, c11, c14 | task-11 |

---

## cap-01 三基石自检

```yaml
id: cap-01
title: 三基石自检——判断股权投资的三个世界观前提
type: principle/framework
validation_version: task-first-v2
source_evidence:
  - source_id: ziliaoji
    location: 开篇总纲「三大基石」
  - source_id: toutiao
    location: 三大基石反复表述
V1_source_sufficiency:
  passed: true
  reason: 资料集开篇明确列出三条基石，多份资料反复印证，足以构造自检清单
V2_executability:
  passed: true
  check_mode: walkthrough
  input: 一位投资者认为「现金最安全，股票是赌场」
  expected: 逐条核对三基石，指出其在「股权是最好资产」一条上不认同，提示后续方法不适用
  observed: 按三基石清单逐条判定，结论一致
V3_task_utility:
  passed: true
  expected_benefit: 在授课/咨询前先确认前提，避免向不认同者强推方法
decision: verified
```

## cap-02 三层思维诊断

```yaml
id: cap-02
title: 三层思维诊断——企业好/价格好/框架对
type: framework
validation_version: task-first-v2
source_evidence:
  - source_id: toutiao
    location: 2024-05-14 三层思维完整表述
  - source_id: ziliaoji
    location: 开篇总纲「三个层次」
  - source_id: blog-vol1
    location: 底线基础思维相关
V1_source_sufficiency:
  passed: true
  reason: 头条文集给出最完整的三层表述（正向/逆向/财富复利），资料集有对应总纲，多源一致
V2_executability:
  passed: true
  check_mode: walkthrough
  input: 「这家公司增长快，所以我高价买入也值得」
  expected: 判定为只用第一层（企业好）而跳过第二层（价格好），提示补做估值与安全边际
  observed: 三层归位后能明确定位缺陷
V3_task_utility:
  passed: true
  expected_benefit: 给投资者一个可复用的自检语言，快速定位判断偏在哪一层
decision: verified
```

## cap-03 净资产为锚估值

```yaml
id: cap-03
title: 净资产为锚估值——静态价值+安全边际检查
type: framework/calculation
validation_version: task-first-v2
source_evidence:
  - source_id: blog-vol2
    location: 《底线基础思维》《内在价值和市场价值》
  - source_id: xueqiu
    location: 净资产相关多处
V1_source_sufficiency:
  passed: true
  reason: 原文完整给出「净资产是锚、资产收益一体两面、市净率是实估」及定量分析路径，含作者自认局限
V2_executability:
  passed: true
  check_mode: walkthrough
  input: 某银行 PB=0.6、PE=5、股息率 5%，问是否有底线保护
  expected: 按净资产为锚检查表判定折价与分红，指出轻资产行业不适用
  observed: 检查表可执行，边界明确
V3_task_utility:
  passed: true
  expected_benefit: 把抽象的「低估」变成以净资产为中心的确定性检查，减少遗漏
decision: verified
```

## cap-04 三低一高选股口径

```yaml
id: cap-04
title: 三低一高选股口径——低PB/低PE/低换手率+高股息率
type: framework/principle
validation_version: task-first-v2
source_evidence:
  - source_id: blog-vol2
    location: 三低一高相关
  - source_id: xueqiu
    location: 雪球群问答给出权威定义
V1_source_sufficiency:
  passed: true
  reason: 作者本人在雪球问答给出精确定义（低市净率/低市盈率/低换手率/高股息率），多处印证
V2_executability:
  passed: true
  check_mode: walkthrough
  input: 一只股票 PB=2.5、PE=30、股息率 1%，问是否符合买入口径
  expected: 逐项判定不符合三低一高，提示不进入买入候选
  observed: 四项口径可逐条核对
V3_task_utility:
  passed: true
  expected_benefit: 提供可量化的筛选门槛，减少情绪化买入
decision: verified
```

## cap-05 道术分离决策

```yaml
id: cap-05
title: 道术分离——以投资之道约束交易之术
type: framework
validation_version: task-first-v2
source_evidence:
  - source_id: blog-vol2
    location: 《投资之道与交易之术》
V1_source_sufficiency:
  passed: true
  reason: 原文完整论述道术关系、冲突时道优先、以企业价值为买卖依据
V2_executability:
  passed: true
  check_mode: walkthrough
  input: 想因股价涨了10%而卖出
  expected: 判定这是术（涨跌）而非道（价值），提示回到企业价值判断
  observed: 能明确区分并给出决策建议
V3_task_utility:
  passed: true
  expected_benefit: 给日常买卖冲动一个明确的判定闸门
decision: verified
```

## cap-06 攒股记分牌

```yaml
id: cap-06
title: 攒股记分牌——从股价市值切换到股权数量
type: framework
validation_version: task-first-v2
source_evidence:
  - source_id: voice-2025h1
    location: 攒股、记分牌多处
  - source_id: blog-vol2
    location: 《回归股权投资的本质》
V1_source_sufficiency:
  passed: true
  reason: 作者反复强调记分牌切换是「很关键」的转折，给出股权数量作为目标函数
V2_executability:
  passed: true
  check_mode: walkthrough
  input: 投资者每天看市值涨跌决定心情与操作
  expected: 给出记分牌切换方案（跟踪股数/分红再投股数），明确不与股价比较
  observed: 可产出具体跟踪指标
V3_task_utility:
  passed: true
  expected_benefit: 最反直觉但最能改变行为，减少追涨杀跌
decision: verified
```

## cap-07 股息管道规划

```yaml
id: cap-07
title: 股息分红管道——把股权当作产息资产的规划
type: framework
validation_version: task-first-v2
source_evidence:
  - source_id: voice-2025h1
    location: 投资终极目标是打造股息分红管道
  - source_id: blog-vol2
    location: 股权债券/息票
V1_source_sufficiency:
  passed: true
  reason: 原文完整给出「股权债券、息票、分红再投」的现金流模型
V2_executability:
  passed: true
  check_mode: walkthrough
  input: 持有100万股某银行，股息率5%，问如何规划现金流
  expected: 计算年分红→说明再投攒股机制→给出管道规划
  observed: 可产出可核对的现金流规划
V3_task_utility:
  passed: true
  expected_benefit: 把投资目标从「赚差价」转为「建现金流管道」
decision: verified
```

## cap-08 周期逆向操作

```yaml
id: cap-08
title: 周期逆向——一致预期极差时买、极好时卖
type: framework
validation_version: task-first-v2
source_evidence:
  - source_id: blog-vol1
    location: 《让银行股的利空来的更猛烈一些吧》
  - source_id: voice-2025h1
    location: 牛市不猜顶、熊市不猜底
V1_source_sufficiency:
  passed: true
  reason: 原文给出逆向操作的具体判断标准与牛熊应对
V2_executability:
  passed: true
  check_mode: walkthrough
  input: 市场一致看好某板块、媒体唱赞歌
  expected: 判定进入「预期极好」区间，提示逐步兑现/轮动而非追高
  observed: 逆向规则可执行
V3_task_utility:
  passed: true
  expected_benefit: 避免高位接盘与低位割肉
decision: verified
```

## cap-09 轮动决策

```yaml
id: cap-09
title: 轮动决策——高估换低估的价值再配置
type: framework/calculation
validation_version: task-first-v2
source_evidence:
  - source_id: blog-vol2
    location: 三种卖出法的排除决策
  - source_id: voice-2025h1
    location: 轮动前提条件与30%市净率差阈值
V1_source_sufficiency:
  passed: true
  reason: 原文给出三种卖出法的排除过程、轮动前提条件与数值阈值
V2_executability:
  passed: true
  check_mode: walkthrough
  input: 持仓PB=1.2、另一同业PB=0.8且股息率更高
  expected: 判定符合轮动条件，说明排除法结论与代价
  observed: 可执行并给出代价提示
V3_task_utility:
  passed: true
  expected_benefit: 防止把追涨杀跌误认为轮动
decision: verified
```

## cap-10 小散能力圈

```yaml
id: cap-10
title: 小散能力圈——承认不可知，改用确定性线索
type: framework
validation_version: task-first-v2
source_evidence:
  - source_id: blog-vol1
    location: 《对投资平安银行的再思考》
  - source_id: voice-2025h1
    location: 能力圈相关
V1_source_sufficiency:
  passed: true
  reason: 作者以自身为例（无法评估银行坏账）完整论述
V2_executability:
  passed: true
  check_mode: walkthrough
  input: 投资者想判断某银行的坏账风险
  expected: 判定超出小散能力圈，改用净资产/大股东行为/分红等确定性线索
  observed: 可产出可知/不可知清单
V3_task_utility:
  passed: true
  expected_benefit: 保护散户不去做不可能的判断
decision: verified
```

## cap-11 心性自律

```yaml
id: cap-11
title: 心性自律——三大信仰与操作纪律
type: principle
validation_version: task-first-v2
source_evidence:
  - source_id: voice-2025h1
    location: 三大信仰、修心三法门、闲钱投资+融资上限20%
  - source_id: blog-vol1
    location: 长期持有相关
V1_source_sufficiency:
  passed: true
  reason: 原文给出三大信仰、修心法门与明确的融资上限（20%）纪律
V2_executability:
  passed: true
  check_mode: walkthrough
  input: 投资者想用融资加倍买入
  expected: 对照纪律判定超出20%上限，提示风险
  observed: 可给出明确判定
V3_task_utility:
  passed: true
  expected_benefit: 把心性要求变成可检查的纪律清单
decision: verified
```

---

## 判定汇总

- **verified**: cap-01 ~ cap-11（11 个能力单元，全部通过 V1/V2/V3）
- **reference**: 无独立可执行性但有来源价值的内容 → 见 references.md
- **needs_review**: 见 needs-review.md
- **rejected**: 重复候选已在聚合中合并；无原文依据的候选无

## 用户轻确认提示

11 个能力单元全部通过三重验证。它们对应 11 项读者任务，覆盖完整。
注意：verified ≠ 独立 Skill。下一阶段（1.6）将按五条判据决定哪些成为独立入口，其余保留为能力卡。
