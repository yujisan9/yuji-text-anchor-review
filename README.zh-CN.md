# Text Anchor Review — 补充近似搜索的轻量级精确匹配库

[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [MIT 版本 0.1.0a4](https://github.com/yujisan9/yuji-text-anchor-review/releases/tag/v0.1.0a4) | [官方网站](https://yuji-library-project.wry-peach-5899.chatgpt.site) | [PyPI](https://pypi.org/project/yuji-text-anchor-review/)

**补充近似搜索。精确核验。存在歧义时保留待定。**

使用已有的搜索或 AI 工具广泛发现候选项，在最终确认和保存之前，根据保留的原文核对文字及位置。即使文档经过修订，也只确认满足严格条件的位置，不猜测、不删除不确定的候选项。

Text Anchor Review 是用于这一最终核验环节的轻量级 Python 库。给定原始及目标文本快照，以及独立保存的可信签发记录，它按照明确的契约核验逐字文本、位置、唯一性和记录一致性。

- **保持探索灵活：** RapidFuzz、Python 的 `difflib`、LangExtract 等 AI 信息抽取工具或 RAG 可用于发现候选项，本库补充而非替代这些工具。
- **确认或 HOLD（保留待定）：** 仅确认满足精确条件的局部位置；歧义、变化或其他未核实的候选项交由后续判断。HOLD 并不代表信息为假。
- **轻量：** MIT alpha 版 wheel 仅 11,398 字节，无外部运行时依赖，不需要外部 AI 服务或 API 密钥。 (0.1.0a4)

数学模型与有条件的形式化验证为部分确认规则及库内匹配算法的终止性质提供依据，并非整个 Python 实现的完全机器证明。请参阅下文的契约和验证范围，自行判断是否适合应用。上述工具只是候选发现的示例，不代表官方集成或推荐。建议在探索阶段保持广度，在必要环节严格验证；这不意味着提前精确核验总是不合适。本库不验证语义真伪或来源真实性。

## 保留歧义，交由后续判断

HOLD 是正式的核验结果，而非失败。不把未解决的判断当作确认；将保留原因及可用证据交给后续环节。由用户、AI 或其他系统判断，并可补充信息后重新核验。调用方负责该流程；不保证自动执行或答案正确。资源限制可能导致不返回部分证据。

无法确认精确位置时保留返回状态，不猜测偏移量。不匹配、不确定或资源限制均不判定信息真伪。

## 擅长与不适用的任务

| 优势 | 局限或范围之外 |
| --- | --- |
| 字符级逐字完全匹配 | 模糊搜索、拼写变化及改写 |
| 精确局部字符位置 | 语义理解 |
| 修订快照中的有条件定位 | 原始精确上下文已改变的锚点追踪 |
| 全部重叠出现次数统计 | 猜测歧义候选的意图 |
| 来源标识、快照摘要及可信签发记录的比较 | 来源认证、论断证明或事实真伪判定 |

## 工作流程

1. **发现：** 近似搜索、AI 抽取或 RAG 广泛而灵活地寻找候选项。
2. **发现之后：** 调用方在原文中核实预期选区，独立保留可信签发记录。
3. **最终核验：** 确认和保存前，按精确契约比较提交记录和目标快照。
4. **确认或 HOLD：** 合格结果确认局部位置；歧义、变化、未知或超出预算的候选保持未确认，交由后续判断。

## 适用场景

- 深度研究与 RAG：核对保存文本中的引用位置。
- 引用与来源管理：比较来源标识字段和局部快照摘要。
- 文档修订与数据审计：重新定位不变且唯一的上下文，否则待定。

不适合作为模糊搜索引擎、语义相似性模型、事实核查器、来源认证服务或通用高速子串搜索器。简单的单文档匹配可能只需 Python 标准库。

## 安装

需要 Python 3.12 或 3.13。0.1.0a4 是 MIT 许可的 alpha 预发布版，相比 0.1.0a3 没有运行时行为变更。在隔离环境中使用提供的 wheel 或源码包。发行名为 `yuji-text-anchor-review`，导入名为 `text_anchor_review`。从 [0.1.0a4 发布页](https://github.com/yujisan9/yuji-text-anchor-review/releases/tag/v0.1.0a4) 下载 wheel 或完整源码包。

```sh
python -m pip install --no-deps ./yuji_text_anchor_review-0.1.0a4-py3-none-any.whl
```

PyPI:

```sh
python -m pip install --pre --no-deps yuji-text-anchor-review
```

## 示例：广泛发现，严格确认

```python
from dataclasses import replace
from difflib import get_close_matches
from text_anchor_review import Source, Snapshot, Session

source = Source("https://example.invalid/article",
                "https://example.invalid/article", "plain-body-v1")
original = Snapshot.from_text(source, "A small leaf grows.")
trusted = Session(original).issue(8, 12)  # selects "leaf"
# In production, store trusted independently at issuance.
# This copy simulates a separately submitted record.
submitted = replace(trusted)

for text in ("Note: A small leaf grows.",
             "A small leaf grows. A small leaf grows.",
             "A large leaf grows."):
    assert get_close_matches(original.text, [text], n=1, cutoff=0.5)
    target = Snapshot.from_text(source, text)
    result = Session(original, target).locate_issued(
        submitted, trusted, max_text_chars=4096, max_anchor_chars=1024
    )
    print(result["state"], result.get("offset"))
```

预期输出：

```text
CONTEXT_EXACT_RELOCATED 14
CONTEXT_AMBIGUOUS None
CONTEXT_CHANGED_TERM_PRESENT None
```

调用方必须确保来源标识、提取的纯文本及可信签发记录适当并独立可信。切勿从提交的候选构造可信记录；本库不获取 URL、不认证作者，也不提供信任存储。

## 契约与局限

`Source` 描述请求的 URL/标识、实际 URL/标识与提取范围；`Snapshot` 包含非空、不可变的纯文本及其本地 SHA-256。`Session.issue(lo, hi, pad=32)` 签发带版本的证明记录，区间为 Python 字符串半开区间（Unicode 码点，而非字节或字素偏移）。

使用 `locate_issued(proof, expected, max_text_chars=..., max_anchor_chars=...)` 比较独立签发记录并设置资源限制。底层 `locate(proof)` 仅检查规范化的本地证明，不核对区间/pad 是否属于独立签发的选区，也不施加这些限制。

同一来源且未改变的正文保留原始选区；否则只有精确原上下文在原始及目标文本中均唯一、且选定文字完全相同，才确认位置。不执行规范化、空白修复或模糊匹配。

| 结果 | 含义 |
| --- | --- |
| SAME_BODY | 同一原始正文和选区 |
| CONTEXT_EXACT_SAME_POSITION / CONTEXT_EXACT_RELOCATED | 唯一精确上下文；局部位置已确认 |
| TERM_ONLY_HOLD / ORIGIN_CONTEXT_AMBIGUOUS / CONTEXT_AMBIGUOUS | 上下文不足或有歧义 |
| CONTEXT_CHANGED_TERM_PRESENT / TERM_ABSENT_IN_SNAPSHOT | 未找到原始精确上下文 |
| SOURCE_ID_OR_SCOPE_HOLD / TARGET_UNKNOWN | 来源标识或目标未核实 |
| ISSUED_PROOF_MISMATCH_HOLD / RESOURCE_LIMIT_HOLD | 独立签发记录不匹配或超出限制 |

契约外的类型或区间可能引发异常。调用方提供的字符数限制不是一般 CPU 时间/RSS 上限，也不包括之前的数据获取或快照创建。异常、非确认状态及缺失输入应视为未确认，而不是主张为假的证据。

**精确匹配不等于语义真实或来源证明。** 若相同上下文被复制到其他地方而预期指代发生变化，局部精确定位仍可能成功。不保证签名核验、来源真实性、论断支持、所有输入的安全性或语义同一性。

## 设计理念：区分安全性与终止性

本库源自独立开发的音乐播放列表深度研究引擎。

- **安全性（防止错误确认）：** 明确哪些条件可以支持确认；无法确定时返回 HOLD。
- **终止性：** 母体引擎采用两种收敛条件：根据探索进展和新发现判断的自然收敛，以及根据数学定义的结束条件判断的数学收敛。

母体引擎采用 OR 规则：**自然收敛或数学收敛任一成立时停止（STOP）。** 单轮无新发现、来源不可用或某个候选 HOLD，本身都不是收敛的证据。

**存在歧义时保留待定，确认收敛时停止。**

这是开发背景，不是本包的功能声明。Text Anchor Review 负责局部精确核验和 HOLD，不判断整体研究过程是否收敛。其内部有限文本匹配的终止性质是下文所述有条件数学验证的独立主题。其他独立库也在研究开发中。

## 形式化验证：已确认的范围

数学模型、机器检查的验证条件和独立回归测试支持精确核验。属于**部分、有条件的形式化验证**，不是整个 Python 库的机器证明。公开 MIT 0.1.0a4 的核心实现与该研究检查的实现逐字节一致。

| 范围 | 证据与适用边界 |
| --- | --- |
| 可靠性、完备性和唯一性 | 在所述契约下，模型级局部精确匹配、唯一上下文重新定位及确认/HOLD 互斥条件 |
| 内部匹配终止性与出现次数统计 | Z3 检查任意有限长度 KMP 局部引理、前缀/回退不变量、窗口分割及抽象控制；数学归纳法组合条件。复杂度界有条件，混合搜索无无条件线性时间界 |
| 与 Python 源码对应 | 已选实际 AST 派生路径和循环转移；依赖明示的原语假设及正确初始化的有限精化 |
| 反例与回归 | 有意源码变异及独立预期结果测试，Python 3.12/3.13 正常回归共 4,227,552 次，观察到的不一致为零；有限测试不是全输入证明 |

初始模型检查 117 项中，否定条件 92 UNSAT、23 SAT（可达或反例对照）、2 UNKNOWN。随后一般长度工作 54 项局部义务 UNSAT，另以约束 Horn 子句检查 4 项抽象控制义务。所选 AST 输出路径 20 UNSAT、40 SAT（含可达、变异）、1 UNKNOWN。源码搜索/控制精化 51 UNSAT（46 非空泛、5 不可达），17 SAT（16 变异反例、1 缺失抽象假设）。各组不可相加为证明总数。UNSAT 仅表示在模型和假设下否定式不可满足；SAT、UNKNOWN 不是证明成功。部分假设由具体见证验证；求解器及模型仍属于可信基础。

**限制：** 假定有效不可变文本，正确初始化 Source/Snapshot/Session，独立可信签发记录，Python 内置函数、Unicode、数组、正则、哈希及缓存的语义，以及可用有限资源。未建立整个实现/VM 等价、AST 翻译的一般正确性、每一证明对象的独立内核检查及无条件最坏资源界。不证明 SHA-256 无碰撞、来源真实性、语义同一性或事实真伪。不主张竞争库没有形式化验证。

## 实测优势及适用条件

公开 MIT alpha 0.1.0a4 wheel 为 11,398 字节（约 11 KB），完整源码包 22,413 字节。无外部运行时依赖，无外部 AI 服务及 API 密钥；预发布版，旧 a3 许可不变。

CPython 3.12/3.13 的既有同契约回归共 4,227,552 次正常测试（各 2,113,776 次，不是 420 万份不同真实文档），未观察到不一致。包括合成输入、独立参考、签发记录篡改及反例；形式验证有明确前提，并非 Python 实现与原语的普遍证明。

稠密重复合成负载：65,536 个重复字符，64,513 个重叠目标出现，**全数统计**，比较相同完整输出的标准库重叠 `str.find` 循环：

| 环境 | 本库 / 标准库（既有中位数） |
| --- | --- |
| Python 3.12 | 16.90 / 217.69 ms |
| Python 3.13 | 15.93 / 165.82 ms |
| MIT a4，Python 3.12.16 | 16.42 / 206.49 ms（12.57x） |
| MIT a4，Python 3.13.5 | 14.44 / 147.75 ms（10.23x） |

a4 测量使用预构建快照、5 组交替测试，每组 3 次查询。外部下载的干净安装在两种解释器中各 40/40 测试通过。性能结论仅限该稠密完整输出场景，不保证普遍速度；只需状态和位置时，简单 Python 实现可能更快。不主张新颖性、全面速度优势或市场采用。源码包的 `benchmarks/compare_full.py` 可在安装后运行，报告计时、同契约检查、Python 版本与大小，结果因环境而异；私有详细研究语料不分发。

## 可选：与 LangExtract 结合（独立示例）

[LangExtract](https://github.com/google/langextract) 提取候选并对齐到原文。即使关闭模糊及部分匹配，词元级精确匹配也不一定是字符级逐字匹配（大小写、空白）；这是契约差异，不是缺陷。

单文档常只需边界与 Python 切片比较。对改订文档及独立签发记录，本库提供额外的封装精确核验。候选不是可信回执：先验证边界、文本、预期选区，再独立保存签发记录；重复文字且无权威选区应保持未确认。

完整源码包附带 `examples/langextract_example.py`，使用 LangExtract 1.7.3 实际 Resolver 和固定 JSON（无 LLM 调用）。另行安装 `python -m pip install langextract==1.7.3`，安装本库 wheel，解压源码包后在根目录运行 `python examples/langextract_example.py`。LangExtract 不是本库运行时依赖，示例输出为：

```text
CONTEXT_EXACT_RELOCATED 14
CONTEXT_AMBIGUOUS None
CONTEXT_CHANGED_TERM_PRESENT None
```

受控 Python 3.12.16 测试中，两个 Resolver 策略各自 212/212 合成样例与独立切片判定一致（65 唯一逐字位置确认，139 待定，8 未从候选恢复）；非 212 个成功抽取。150 个修订样例中 4 个在签发前待定，余 146 个本库和标准 Python 全契约实现均与独立判定 146/146 一致（71 确认、75 非确认）。8 个故意非法区间/正文变异被拒绝。实际公开 `lx.extract` API 也用固定输出的本地模型验证。真实 LLM 准确率与独立生产采用未证实；标准 Python 可替代该契约，本库价值在于经过测试的小型封装接口。

这是非官方独立验证示例，非 Google 官方集成、合作或推荐。LangExtract 使用独立 [Apache-2.0 许可](https://github.com/google/langextract/blob/main/LICENSE)，不再分发其代码或变更许可。

## 许可与反馈

自 **0.1.0a4** 起，采用 [MIT License](https://opensource.org/license/mit)（SPDX: MIT）；依据条款（保留版权和许可声明等）允许商用、非商用、修改、再分发、再许可及销售。见 LICENSE 与 NOTICE。本许可仅覆盖发布软件及相关文档，不授权其他项目或资产。旧 0.1.0a3 保留原 PolyForm Noncommercial 1.0.0 条款，MIT 分发请使用 0.1.0a4。

项目方向与发布：Yuji Library Project，借助 AI 开发及验证，不暗示第三方推荐或隶属。报告错误请包括最小合成示例、Python 版本、预期与实际状态、复现方法；勿提交机密文档、凭据或个人信息。

**Yuji Library Project**

*轻量、精确。为补充而设计，而非替代。*
