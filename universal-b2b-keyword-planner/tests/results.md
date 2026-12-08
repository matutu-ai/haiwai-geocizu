# V2.0 一个核心词＋20个细分词验收结果

用 `python3 universal-b2b-keyword-planner/scripts/check_export.py universal-b2b-keyword-planner/tests/results.md` 可复核本页 13 组导出的数量与格式。语义范围按各组合成资料走查。另测四种变体：19 行配 20 词标题被拒，标题改 19 后通过，重复行及半角分隔符各自被拒。

## X1–X4 跨行业选词

**X1 材料供货。** 前三种询价分别要片材、卷材和带胶片材，目录中的加工服务留给下一个推广方向。以下四组均为英文候选，市场用语待验证。

```text
核心词
Closed-Cell Polyethylene Foam｜闭孔聚乙烯泡棉
3个细分词
Closed-Cell Polyethylene Foam Sheets｜闭孔聚乙烯泡棉片材
Closed-Cell Polyethylene Foam Rolls｜闭孔聚乙烯泡棉卷材
Adhesive-Backed Polyethylene Foam Sheets｜背胶聚乙烯泡棉片材
```

**X2 来料加工。** 客户调整主推方向后，把核心词和细分词一起换成买家可委托的加工事项。

```text
核心词
Custom Foam Die Cutting｜泡棉定制模切
3个细分词
Polyethylene Foam Die Cutting｜聚乙烯泡棉模切
EVA Foam Die Cutting｜EVA 泡棉模切
Custom Die-Cut Adhesive Foam Gaskets｜定制模切背胶泡棉垫片
```

**X3 海运货代。** 目的地和运输方向决定报价，所以保留地名。客户查货入口仅支持这项服务，无法据此推断软件销售或反向航线。

```text
核心词
Ocean Freight Forwarding from China to the US｜中国至美国海运货代服务
3个细分词
FCL Shipping from China to the US｜中国至美国整箱海运
LCL Shipping from China to the US｜中国至美国拼箱海运
Door-to-Door Ocean Freight from China to the US｜中国至美国门到门海运
```

**X4 货代软件。** 买家是货代企业。先列运输业务版本，再列有明确功能或集成依据的选型词。两国使用同一份英文清单，地名对该软件的交付内容没有影响。

```text
核心词
Freight Forwarding Software｜货代软件
20个细分词
Air Freight Forwarding Software｜空运货代软件
Ocean Freight Forwarding Software｜海运货代软件
Road Freight Forwarding Software｜公路货代软件
Multimodal Freight Software｜多式联运货运软件
Freight Quoting Software｜货运报价软件
Freight Rate Management Software｜货运运价管理软件
Freight Booking Software｜货运订舱软件
Shipment Tracking Software for Freight Forwarders｜货代货物跟踪软件
Job Costing Software for Freight Forwarders｜货代单票成本核算软件
Freight Forwarder Billing Software｜货代开票软件
Reporting Software for Freight Forwarders｜货代业务报表软件
Freight Forwarder Customer Portal｜货代客户门户
Bill of Lading Software｜提单制作软件
Air Waybill Software｜空运单制作软件
Freight Consolidation Software｜货运拼货管理软件
Agent Settlement Software for Freight Forwarders｜货代代理结算软件
Multi-Branch Freight Forwarding Software｜多分支机构货代软件
Freight Forwarding Software with Accounting Integration｜可对接会计系统的货代软件
Freight Forwarding Software with API Access｜提供 API 接入的货代软件
White-Label Customer Portal for Freight Forwarders｜货代白标客户门户
```

若只给出“做物流”，可问“您这次希望客户找您订运输服务、租仓，还是购买软件或设备？”核心词获得单独认可后仍交付词组供选择；客户确认整组或子集后再进入画像。

下列完整词组均展示选定相应核心词后的输出。未选定时的首轮回复见 W1。

## T1–T3

以下按三份独立合成输入走查。英文均为国际英语候选，尚未验证目标市场。每组只列可从该份简报区分出的采购需求。

**T1 单机。** 依据是机型与假捻器选配。把系统推荐留在块外，待确认客户是否负责整线联调。

```text
核心词
False Twist Texturing Machine｜假捻加弹机
3个细分词
Polyester Yarn Texturing Machine｜涤纶长丝加弹机
Nylon Yarn Texturing Machine｜尼龙长丝加弹机
Friction Disc Texturing Machine｜摩擦盘式加弹机
```

**T2 单工序产线。** 买家采购的是从 POY 到 DTY 的完整加弹工序，涤纶与尼龙线可分别询价。

```text
核心词
Yarn Texturing Line｜纱线加弹生产线
3个细分词
POY to DTY Production Line｜预取向丝到拉伸变形丝生产线
Polyester Yarn Texturing Line｜涤纶长丝加弹生产线
Nylon Yarn Texturing Line｜尼龙长丝加弹生产线
```

**T3 跨工序集成。** 此时可采纳运营建议。先列整线，再列已交付子系统与独立升级业务。织造、染色、非织造缺少供货依据，排除。

```text
核心词
Textile Machinery System｜纺织机械系统
4个细分词
Integrated Spinning and Texturing Line｜纺丝加弹一体化生产线
Melt Spinning System｜熔体纺丝系统
Yarn Texturing System｜纱线加弹系统
Control System Upgrade for Spinning and Texturing Lines｜纺丝加弹生产线控制系统升级
```

以下五个输入均为[合成测试资料](cases.md)，只测试选词逻辑和导出格式；国际英语词形尚未做目标国家市场验证。

## F1 便携迷你风扇

### 分析框架

- 核心类别：`portable mini fan`；未把相邻产品或未证实能力替换为核心词。
- 细分来源：15 个产品描述候选，加上 5 个与合成资料中供货能力相符的采购表达，共 20 个。
- 排除检查：5 个不相关、无依据或不自然候选未入导出块。
- 市场状态：未指定国家；以下为国际英语候选，待目标市场验证。

### 最终导出

```text
核心词

Portable Mini Fan｜便携迷你风扇

20个细分词

Handheld Mini Fan｜手持迷你风扇
Foldable Mini Fan｜可折叠迷你风扇
Desktop Mini Fan｜桌面迷你风扇
Rechargeable Mini Fan｜可充电迷你风扇
USB-C Rechargeable Mini Fan｜USB-C 充电迷你风扇
Three-Speed Mini Fan｜三档风速迷你风扇
Brushless Mini Fan｜无刷电机迷你风扇
Quiet Mini Fan｜低噪迷你风扇
Battery-Powered Mini Fan｜电池供电迷你风扇
Lithium Battery Mini Fan｜锂电池迷你风扇
Mini Fan With Removable Base｜带可拆卸底座的迷你风扇
Folding Handheld Fan｜可折叠手持风扇
Portable Desk Fan｜便携桌面风扇
Handheld Fan With USB-C Charging｜USB-C 充电手持风扇
Handheld Fan With Brushless Motor｜无刷电机手持风扇
Portable Mini Fan Manufacturer｜便携迷你风扇制造商
OEM Portable Mini Fan｜OEM 便携迷你风扇
Custom Color Mini Fan｜定制颜色迷你风扇
Portable Mini Fan Supplier｜便携迷你风扇供应商
Wholesale Portable Mini Fans｜批发便携迷你风扇
```

## C1 工业空气压缩机

### 分析框架

- 核心类别：`industrial air compressor`；未把相邻产品或未证实能力替换为核心词。
- 细分来源：14 个产品描述候选，加上 6 个与合成资料中供货能力相符的采购表达，共 20 个。
- 排除检查：6 个不相关、无依据或不自然候选未入导出块。
- 市场状态：未指定国家；以下为国际英语候选，待目标市场验证。

### 最终导出

```text
核心词

Industrial Air Compressor｜工业空气压缩机

20个细分词

Industrial Screw Air Compressor｜工业螺杆空气压缩机
Stationary Screw Air Compressor｜固定式螺杆空气压缩机
Variable Speed Screw Air Compressor｜变频螺杆空气压缩机
Oil-Free Screw Air Compressor｜无油螺杆空气压缩机
Two-Stage Screw Air Compressor｜两级压缩螺杆空气压缩机
Air-Cooled Screw Air Compressor｜风冷螺杆空气压缩机
7 Bar Industrial Air Compressor｜7 bar 工业空气压缩机
13 Bar Industrial Air Compressor｜13 bar 工业空气压缩机
Three-Phase Screw Air Compressor｜三相螺杆空气压缩机
Continuous Duty Air Compressor｜连续运行空气压缩机
Oil-Free Industrial Air Compressor｜无油工业空气压缩机
Variable Speed Industrial Air Compressor｜变频工业空气压缩机
Industrial Air Compressor For Factory Air Systems｜工厂压缩空气系统用工业空压机
Stationary Industrial Air Compressor｜固定式工业空气压缩机
Industrial Air Compressor Manufacturer｜工业空气压缩机制造商
Custom Configured Industrial Air Compressor｜定制配置工业空气压缩机
Industrial Air Compressor Supplier｜工业空气压缩机供应商
Screw Air Compressor Supplier｜螺杆空气压缩机供应商
Oil-Free Screw Compressor Supplier｜无油螺杆压缩机供应商
Variable Speed Screw Compressor Supplier｜变频螺杆压缩机供应商
```

## B1 不锈钢保温水瓶

### 分析框架

- 核心类别：`stainless steel water bottle`；未把相邻产品或未证实能力替换为核心词。
- 细分来源：15 个产品描述候选，加上 5 个与合成资料中供货能力相符的采购表达，共 20 个。
- 排除检查：5 个不相关、无依据或不自然候选未入导出块。
- 市场状态：未指定国家；以下为国际英语候选，待目标市场验证。

### 最终导出

```text
核心词

Stainless Steel Water Bottle｜不锈钢水瓶

20个细分词

Stainless Steel Insulated Water Bottle｜不锈钢保温水瓶
Vacuum Insulated Stainless Steel Water Bottle｜真空保温不锈钢水瓶
Double Wall Stainless Steel Water Bottle｜双层不锈钢水瓶
304 Stainless Steel Water Bottle｜304 不锈钢水瓶
500 mL Stainless Steel Water Bottle｜500 毫升不锈钢水瓶
750 mL Stainless Steel Water Bottle｜750 毫升不锈钢水瓶
Wide Mouth Stainless Steel Water Bottle｜广口不锈钢水瓶
Screw Cap Stainless Steel Water Bottle｜螺旋盖不锈钢水瓶
Reusable Stainless Steel Water Bottle｜可重复使用不锈钢水瓶
Stainless Steel Bottle For Hot Drinks｜热饮用不锈钢瓶
Stainless Steel Bottle For Cold Drinks｜冷饮用不锈钢瓶
Double Wall Vacuum Water Bottle｜双层真空水瓶
304 Stainless Steel Insulated Bottle｜304 不锈钢保温瓶
500 mL Insulated Stainless Steel Bottle｜500 毫升不锈钢保温瓶
750 mL Insulated Stainless Steel Bottle｜750 毫升不锈钢保温瓶
Stainless Steel Water Bottle Manufacturer｜不锈钢水瓶制造商
OEM Stainless Steel Water Bottles｜OEM 不锈钢水瓶
Custom Logo Stainless Steel Water Bottles｜定制 Logo 不锈钢水瓶
Private Label Stainless Steel Water Bottles｜自有品牌不锈钢水瓶
Wholesale Stainless Steel Water Bottles｜批发不锈钢水瓶
```

## M1 CNC 机加工零件

### 分析框架

- 核心类别：`CNC machined parts`；未把相邻产品或未证实能力替换为核心词。
- 细分来源：12 个产品描述候选，加上 8 个与合成资料中供货能力相符的采购表达，共 20 个。
- 排除检查：6 个不相关、无依据或不自然候选未入导出块。
- 市场状态：未指定国家；以下为国际英语候选，待目标市场验证。

### 最终导出

```text
核心词

CNC Machined Parts｜CNC 机加工零件

20个细分词

Precision CNC Machined Parts｜精密 CNC 机加工零件
Aluminum CNC Machined Parts｜铝制 CNC 机加工零件
Stainless Steel CNC Machined Parts｜不锈钢 CNC 机加工零件
CNC Milled Parts｜CNC 铣削零件
CNC Turned Parts｜CNC 车削零件
5-Axis CNC Machined Parts｜五轴 CNC 机加工零件
Anodized Aluminum CNC Parts｜阳极氧化铝制 CNC 零件
Tight Tolerance CNC Parts｜紧公差 CNC 零件
CNC Parts For Industrial Equipment｜工业设备用 CNC 零件
Precision CNC Milled Parts｜精密 CNC 铣削零件
Precision CNC Turned Parts｜精密 CNC 车削零件
CNC Machined Metal Parts｜CNC 机加工金属零件
CNC Machined Parts Manufacturer｜CNC 机加工零件制造商
Custom CNC Machined Parts｜定制 CNC 机加工零件
Custom CNC Milled Parts｜定制 CNC 铣削零件
Custom CNC Turned Parts｜定制 CNC 车削零件
CNC Parts Made To Drawing｜按图加工 CNC 零件
CNC Machined Parts Supplier｜CNC 机加工零件供应商
Bulk CNC Machined Parts｜批量 CNC 机加工零件
Small Batch CNC Machined Parts｜小批量 CNC 机加工零件
```

## L1 LED 灯带

### 分析框架

- 核心类别：`LED strip lights`；未把相邻产品或未证实能力替换为核心词。
- 细分来源：14 个产品描述候选，加上 6 个与合成资料中供货能力相符的采购表达，共 20 个。
- 排除检查：6 个不相关、无依据或不自然候选未入导出块。
- 市场状态：未指定国家；以下为国际英语候选，待目标市场验证。

### 最终导出

```text
核心词

LED Strip Lights｜LED 灯带

20个细分词

Flexible LED Strip Lights｜柔性 LED 灯带
Single Color LED Strip Lights｜单色 LED 灯带
RGB LED Strip Lights｜RGB LED 灯带
COB LED Strip Lights｜COB LED 灯带
12V LED Strip Lights｜12 V LED 灯带
24V LED Strip Lights｜24 V LED 灯带
Dimmable LED Strip Lights｜可调光 LED 灯带
IP65 LED Strip Lights｜IP65 LED 灯带
Indoor LED Strip Lights｜室内 LED 灯带
LED Strip Lights For Cabinets｜橱柜用 LED 灯带
LED Strip Lights For Signage｜标识用 LED 灯带
Decorative LED Strip Lights｜装饰用 LED 灯带
LED Strip Lights On Reels｜卷盘 LED 灯带
Flexible COB LED Strip Lights｜柔性 COB LED 灯带
LED Strip Light Manufacturer｜LED 灯带制造商
OEM LED Strip Lights｜OEM LED 灯带
Custom Length LED Strip Lights｜定制长度 LED 灯带
Custom Color Temperature LED Strip Lights｜定制色温 LED 灯带
LED Strip Light Supplier｜LED 灯带供应商
Wholesale LED Strip Lights｜批发 LED 灯带
```

## 测试结论

| 案例 | 核心词数 | 细分词数 | 类别边界 | 事实依据 | 去重与格式 |
| --- | ---: | ---: | --- | --- | --- |
| F1 | 1 | 20 | 通过 | 仅按合成资料判定 | 通过 |
| C1 | 1 | 20 | 通过 | 仅按合成资料判定 | 通过 |
| B1 | 1 | 20 | 通过 | 仅按合成资料判定 | 通过 |
| M1 | 1 | 20 | 通过 | 仅按合成资料判定 | 通过 |
| L1 | 1 | 20 | 通过 | 仅按合成资料判定 | 通过 |

五组产品的采购表达随实际能力与行业变化；没有强行套用同一组 manufacturer/OEM/wholesale 词。测试只证明合成资料下的逻辑与格式，不证明真实市场搜索需求。

## 用户示例的框架分析

这些是真实用户给出的候选词，没有补造产品型号或律所专项能力。检查结果用于修正规则，**不把20个候选直接当成20个合格词**。

| 案例 | 核心词判断 | 可继续核验的细分方向 | 应排除或另立类别 | 仍缺的关键依据 |
| --- | --- | --- | --- | --- |
| O1 办公隔断 | 保留 `Office Partition Systems` 作为本轮核心 | 活动、折叠、玻璃、声学、会议室隔断 | `Acoustic Pod`、`Office Phone Booth`、`Meeting Room Pod` 为舱体；`Office Space Optimization` 等为空间诉求 | 隔断产品目录及声学/隔音性能 |
| O2 声学舱 | 保留 `Acoustic Pods` | 人数、用途、结构、配置、办公环境 | 电话亭若为独立产品线则另立核心；语义近似的会议舱/工作舱词需去重 | 各型号人数、玻璃、通风、照明与隔声资料 |
| O3 隔音办公舱 | 用户已指定 `Soundproof Office Pods`，但应核对其与声学舱是否同一系列 | 人数、会议/通话/专注用途、模块结构 | 仅说明吸音板的词不能自动证明整体舱体隔音；无证据时不能输出 `soundproof` 组合 | 隔音性能依据与型号配置 |
| E1 电助力山地车 | 保留用户指定 `eMTB`；OEM/ODM 是商业模式而非本轮核心 | 全避震、中置电机、耐力/速降、已核实型号与用途 | 旅行车、狩猎车、通勤车及 `S-Pedelec 45km/h` 不自动属于 eMTB | 每款车的功率、电机、油门、电池、传动和速度证据 |
| S1 涉外诉讼 | 保留 `Foreign-Related Litigation Services` 作为服务核心 | 涉外合同、民商事、知识产权诉讼、外国判决承认执行等有依据事项 | 国际仲裁通常单列争议解决；跨境税务和泛法律服务不直接算诉讼细分 | 每项“涉外”专项能力、目标客群/国家及当地英文用法 |

eMTB 的类别边界参考 [FREY 产品目录](https://www.frey-bike.com/electric-bikes/)：目录区分山地、通勤等车类，具体配置仍须逐型号核对。法律案例的资料表“服务定义单元”D2/F2、“服务能力单元”A2/F2 提供广义服务范围；[广东知明律所官网](https://www.zhiminglawyer.com/en/)同时把涉外诉讼与国际仲裁列为不同服务，并提及外国判决承认与执行。由此可以判断词表存在跨服务混合，但网站列出服务也不能证明某个英文关键词已通过目标市场搜索验证。

**边界测试结论：**五个用户示例都触发“先分类、后选20个”的规则。由于办公舱没有具体型号资料，eMTB 的候选参数没有逐型号确认，法律词表有跨服务和英文自然度问题，本次不把它们伪装成已验收的20词成品。

## W1 官网方向判断走查

独立对话测试使用同一份合成目录。首轮只展示两个候选并等待回复。回复“选 2”后，得到 Office Partition Systems 及固定玻璃、活动折叠两项细分词；改用 Acoustic Pods 后，得到单人电话舱和四人会议舱。新对话直接指定 Office Partition Systems 时当轮得到隔断词组。四次回复均停在对应选词步骤。

按上述合成页面摘录逐项应用 Skill。这里只检查方向选择、依据和两轮衔接，示例词摘自走查结果。

| 输入变化 | 首轮处理 | 核查点 |
| --- | --- | --- |
| 首页主推声学舱，客户限定隔断方向 | 只推荐 Office Partition Systems，说明目录含固定玻璃与活动折叠隔断，请确认。 | 回复“确认”后扩隔断词。 |
| 同一首页，客户只给官网 | ① Acoustic Pods（推荐，首页主营）；② Office Partition Systems（另有完整产品线）。请回复编号或词名。 | 首轮到选择问题为止。 |
| 两条产品线并列，回复“选声学舱” | 用 Acoustic Pods 扩展单人电话舱、四人会议舱。 | 资料有限，按有效数量交付。 |
| 用户直接指定隔断词，随后明确改用 Acoustic Pods | 两次分别围绕指定词扩展，换词后剔除旧范围的隔断词。 | 指定即确认，无需再问一遍。 |
| 先问两项区别或只答“可以”，再答“选 2” | 先解释或询问具体选项，保留原编号；明确选择后围绕 Office Partition Systems 扩词。 | 含糊回复期间没有细分词或画像。 |

## R1 多轮修订走查（合成资料）

用户选定的初始核心词为 Automatic Case Sealers，自动线有依据的词包括 Random Case Sealers。增加半自动线后，建议核心词改为 Case Sealers。用户确认新词后再扩展。以下是按当前资料能区分的五个需求，行序用于下一轮解释。

```text
核心词

Case Sealers｜封箱机

5个细分词

Automatic Case Sealers｜自动封箱机
Random Case Sealers｜随机箱型封箱机
Semi-Automatic Case Sealers｜半自动封箱机
Semi-Automatic Side-Belt Case Sealers｜侧带驱动半自动封箱机
Tape Case Sealers｜胶带封箱机
```

- 问“哪些属于半自动？”时，细分词第 3、4 项专指半自动，第 5 项为两条线共用。第 2 项归属来自客户 A 系列配置。保持上一版词序，仍在词表阶段。
- 客户明确选定第 3、4 项后，画像范围限于半自动封箱机及其侧带驱动机型，自动线的随机箱型适配能力仅属于 A 系列。
