---
layout: default
title: "Horizon Summary: 2027-01-01 (ZH)"
date: 2027-01-01
lang: "zh"
---

{% raw %}
> 从 10 条内容中筛选出 4 条重要资讯。

---

**科技新闻**
1. [River-1-Base 宣布以 2.66 万亿参数开放权重](#item-tech-news-1) ⭐️ 7.0/10
2. [Grok 5 公布训练规模与基础设施细节](#item-tech-news-2) ⭐️ 7.0/10
3. [Claude 被指向 Sift 发送私密聊天标题](#item-tech-news-3) ⭐️ 7.0/10
4. [unkernel 将 Linux 内核编译为 WebAssembly](#item-tech-news-4) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [River-1-Base 宣布以 2.66 万亿参数开放权重](https://river.ai/river-1-base) ⭐️ 7.0/10

River AI 宣布 River-1-Base 为一款拥有 2.66 万亿参数的开放权重基础模型，面向希望获取模型权重、开展后续训练的开发者。该规模来自发布方的宣称；所提供的源内容仅包含一条社交媒体链接，无法据此核实权重是否已可下载。现有材料也未提供架构、基准测试、许可条款或硬件需求，因此尚不能判断其实际能力、部署成本或使用限制。

hackernews · jasondavies · 12月31日 18:35 · [社区讨论](https://news.ycombinator.com/item?id=51136885)
{: .source-line}

**「理解发布定位」** 此次发布的定位是开放权重基础模型，而不是已经面向具体业务完成适配的应用。理解这一定位的关键，是区分参数规模与实际可用性：现有材料并未说明后续训练需要什么资源，也没有展示针对客户任务的适配效果。

**「社区关注」** 一位评论者询问具体客户用例，以及企业为何应选择训练如此庞大的模型，而不是微调较小模型；所提供的评论中尚无回答。另一位评论者询问它是否是最大的开放权重模型，但这只是待核实的问题，并非已确立的比较结论。

**标签**: `#AI`, `#open-weight models`, `#base models`, `#fine-tuning`
{: .tag-line}

---

<a id="item-tech-news-2"></a>
### [Grok 5 公布训练规模与基础设施细节](https://spacexsi.com/news/grok-5) ⭐️ 7.0/10

据所附报道，SpaceX Super Intelligence 宣布 Grok 5，报道作者已通过 Grok Build 获得测试版访问权限，但材料未说明全面开放时间。厂商称，该模型采用 1.8 万亿参数的循环 Transformer 架构，以 100 万亿个 token 训练，并首次使用新的 C++ 训练栈，在 22 万块 NVIDIA GPU 上用 11 天完成训练。报道转述 Artificial Analysis 的评分称，Grok 5 得分为 60，比 Grok 4.7 高 25 分，与 Gemini 4 Neon 持平，仍落后于 OpenAI 和 Anthropic 的最佳模型。其在 SpaceX 和 Tesla 工程测试中超过所有公开模型的说法来自厂商内部基准，训练规模、耗时及性能优势尚未在所附材料中得到独立核实。

hackernews · jdoliner · 12月31日 20:43 · [社区讨论](https://news.ycombinator.com/item?id=51138528)
{: .source-line}

**「工程任务也是训练素材」** 补充报道指出，Grok 5 的强化学习使用了 SpaceX 和 Tesla 团队提供的工程任务，包括芯片设计和飞行软件相关问题。这解释了工程应用为何成为此次发布的重点，但训练使用工程任务本身并不能证明模型能泛化到其他组织的实际工作。

**「讨论聚焦训练效率」** programjames 赞赏强化学习栈对灵活性和实验吞吐量的重视，认为这些改动针对了训练瓶颈；GodelNumbering 则关注图表所称的训练速度较 Grok 4.5 提升约 20 倍，并推测资源充足的其他实验室也可能缩短训练周期。这些属于评论者对厂商披露的解读，所附评论没有提供速度比较的完整口径，也不足以证明同样的提升可在其他实验室复现。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.testingcatalog.com/spacexsi-launches-grok-5-in-closed-beta-and-ultra-users/">SpaceXSI launches Grok 5 in closed beta and Ultra users</a></li>

</ul>
</details>

**标签**: `#large-language-models`, `#AI-training`, `#reinforcement-learning`, `#ML-infrastructure`
{: .tag-line}

---

<a id="item-tech-news-3"></a>
### [Claude 被指向 Sift 发送私密聊天标题](https://github.com/DavidBellamy/claude-sift-beacon-evidence) ⭐️ 7.0/10

一份针对 Claude Desktop 的报告指称，客户端通过 Anthropic 域名下的子域向第三方反欺诈服务 Sift 发送了明文聊天标题，以及设备信息和聊天链接等数据。所附 Claude 官方支持文章的标题承认，聊天标题和位置数据曾被错误分享给反欺诈服务商。不过，提供的材料未包含该文章正文或完整取证内容，尚不足以核实子域是否用于掩饰追踪、具体硬件遥测范围，以及企业客户是否同样受到影响；受影响版本、时间范围和修复状态也未明确。

hackernews · saaaaaam · 12月31日 16:22 · [社区讨论](https://news.ycombinator.com/item?id=51134890)
{: .source-line}

**「为何标题也涉及隐私」** 聊天标题并非对话全文，但仍可能直接透露对话主题；举报者称，被发送的标题中包含个人健康查询。因此，此事涉及的不只是设备遥测，还包括可能暴露敏感主题的聊天元数据，但现有材料不能据此证明完整对话正文也被传出。

**「社区关注」** 部分评论者认为，即使出于反欺诈目的，向第三方发送私密聊天标题也难以接受，并对其他 Claude 客户端的数据收集提出疑问；这些疑问并非其他客户端存在同类行为的证据。一位自称曾在 Sift 工作的评论者解释，客户通常利用其风险信号触发额外身份验证，但这只是对服务用途的说明，不能证实本次数据收集的范围或合理性。

**标签**: `#AI privacy`, `#Claude Desktop`, `#Third-party telemetry`, `#Data exposure`
{: .tag-line}

---

<a id="item-tech-news-4"></a>
### [unkernel 将 Linux 内核编译为 WebAssembly](https://simonwillison.net/2026/Dec/31/unkernel/) ⭐️ 7.0/10

Pooya Parsa 的新项目 unkernel 将真实的 Linux 内核编译为 WebAssembly，可在浏览器中运行；配套的 unkernel-rs 提供 Rust 和 Python 包，使用 Wasmtime 运行 Linux 7.x 微型虚拟机。Simon Willison 给出了通过 uv 临时加载 Python 包、创建虚拟机并执行 uname -a 的示例，其输出显示内核版本为 7.3.4+。Willison 认为这一方案比模拟整台计算机更小、更快，并看好其作为服务端代码沙箱的潜力，但这篇简短介绍没有提供性能基准或安全验证。

rss · Simon Willison · 12月31日 23:47
{: .source-line}

**「与整机模拟的区别」** Willison 此前尝试过用 v86 在 WebAssembly 中运行 Linux；据他的介绍，v86 模拟的是整台计算机，而 unkernel 的系统调用由编译为 WebAssembly 的 Linux 内核直接处理。这里的关键区别是运行路径，而不是用一个类似 Linux 的接口替代真实内核。

**标签**: `#WebAssembly`, `#Linux`, `#Open Source`, `#Sandboxing`, `#Wasmtime`
{: .tag-line}

---
{% endraw %}
