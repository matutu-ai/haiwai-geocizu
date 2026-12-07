# 海外选词 · Universal B2B Keyword Planner

上传国际版 GEO 下单表、产品资料或提供官网后，从[选词 Skill](universal-b2b-keyword-planner/SKILL.md)开始。下单表中哪怕有一张表叫“九大单元”，它在这里的用途也是提供产品和业务事实。

**在聊天里使用**　上传资料，复制下面这段话即可：

> 请读取 https://raw.githubusercontent.com/matutu-ai/haiwai-geocizu/main/universal-b2b-keyword-planner/SKILL.md ，按这份海外选词规则分析附件。请先在聊天里直接给出 1 个推荐核心词和 20 个有效英文细分词，逐行附中文含义。看过整组后我再确认或调整。附件只用于本次选词。

若当前聊天无法读取网页，可把 [SKILL.md 原文](https://raw.githubusercontent.com/matutu-ai/haiwai-geocizu/main/universal-b2b-keyword-planner/SKILL.md) 与客户资料一起作为附件，并写明“按附件中的选词规则执行”。

| 时点 | 当前交付 |
| --- | --- |
| 客户尚未指定核心词 | 根据前 1–2 项主推产品推荐一个英文核心词，当轮交付对应细分词。整组之后可提示其他有依据的方向。 |
| 客户选定或明确指定核心词 | 给出 1 个核心词和约 20 个有依据的细分词，每行采用“英文关键词｜中文含义”。 |
| 客户明确换词或调整范围 | 核对核心词是否覆盖新范围，保留适用词，交付修订后的完整词组。 |
| 客户询问某个词属于哪条产品线 | 对照上一版词表的行序和实际型号解释，指出跨系列共用词。 |
| 客户确认整组或选定子集 | 按已确认的业务范围生成九大画像。 |

在本仓库项目内，Codex 可通过 `$universal-b2b-keyword-planner` 调用，Claude Code 的项目入口指向同一份规则。
