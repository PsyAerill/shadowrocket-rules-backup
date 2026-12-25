# Shadowrocket 规则私有备份

每天北京时间 13:27（UTC 05:27），GitHub Actions 从两个公开仓库读取 35 份文件，原样保存在 [rules](rules/) 目录。实际启动时间取决于 GitHub 的任务队列。备份与正在使用的 Shadowrocket 配置相互独立。

| 来源 | 备份内容 |
| --- | --- |
| [SynlenceLab / SynlenceRule](https://github.com/SynlenceLab/SynlenceRule#数据来源与许可证) | main 分支的 34 份 Shadowrocket 分流表，各文件保留来源标注。上游项目及其聚合数据适用各自许可证。 |
| [Johnshall / Shadowrocket-ADBlock-Rules-Forever](https://github.com/Johnshall/Shadowrocket-ADBlock-Rules-Forever) | release 分支的 [sr_ad_only.conf](https://github.com/Johnshall/Shadowrocket-ADBlock-Rules-Forever/blob/release/sr_ad_only.conf)，作者为 Moshel、Johnshall 和项目贡献者，适用 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)。 |

## 查看与恢复

1. 在 Actions 中打开 **Back up Shadowrocket rules**。可以查看最近一次执行日志，或选择 **Run workflow** 立即运行。
2. 日志列出两份上游提交编号和校验结果。下载失败、格式异常、分流条数与文件头不符，或单个文件体积较上一版缩小超过 30% 时，本次备份停止，上一版保留。
3. 在仓库的提交历史里选择目标日期，打开 rules 目录并下载需要的文件。只有文件内容变化时才会产生新提交。

同步只读取 [sync.py](sync.py) 中列出的公开规则。工作流使用本次运行的 GitHub 临时令牌，不需要保存个人令牌。请保持此仓库私有，避免加入节点、订阅链接和个人配置。
