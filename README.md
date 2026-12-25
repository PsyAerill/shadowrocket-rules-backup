# Shadowrocket 规则镜像

每天北京时间 13:27（UTC 05:27），[GitHub Actions](https://github.com/PsyAerill/shadowrocket-rules-backup/actions/workflows/backup.yml) 从两个公开仓库读取 35 份文件，原样保存在 [rules](rules/) 目录。实际启动时间取决于 GitHub 的任务队列。同步失败时，原有链接继续提供上一次校验通过的版本。

## iPhone 导入

复制 [iPhone.conf 的下载链接](https://cdn.jsdelivr.net/gh/PsyAerill/shadowrocket-rules-backup@main/iPhone.conf)，在 Shadowrocket 的「配置」页面点击右上角「＋」，粘贴并下载。点击文件选择「使用配置」，再把首页的「全局路由」设为「配置」。

配置使用手机已有节点。ChatGPT、Claude 和 Gemini 的主要域名由 AI-SV 组处理，优先匹配名称中含硅谷、矽谷或 Silicon Valley 的节点，备用策略跟随首页。导入后请检查「硅谷节点」分组是否匹配到目标线路。

## 单独引用规则表

以下链接通过 jsDelivr 读取本仓库的 main 分支，缓存可能导致更新延迟。将所需的规则放在配置文件的 `[Rule]` 段、其他可能匹配同一域名的通用规则之前。以下示例使用内置策略，具体策略可以换成自己的分组名。

```ini
RULE-SET,https://cdn.jsdelivr.net/gh/PsyAerill/shadowrocket-rules-backup@main/rules/sr_ad_only.conf,REJECT
RULE-SET,https://cdn.jsdelivr.net/gh/PsyAerill/shadowrocket-rules-backup@main/rules/AI.list,PROXY
```

仓库提供通用配置和规则表，不含节点凭据、订阅链接或个人配置。

## 来源与许可

| 来源 | 备份内容 |
| --- | --- |
| [SynlenceLab / SynlenceRule](https://github.com/SynlenceLab/SynlenceRule#数据来源与许可证) | main 分支的 34 份 Shadowrocket 分流表，各文件保留来源标注。上游项目及其聚合数据适用各自许可证。 |
| [Johnshall / Shadowrocket-ADBlock-Rules-Forever](https://github.com/Johnshall/Shadowrocket-ADBlock-Rules-Forever) | release 分支的 [sr_ad_only.conf](https://github.com/Johnshall/Shadowrocket-ADBlock-Rules-Forever/blob/release/sr_ad_only.conf)，作者为 Moshel、Johnshall 和项目贡献者，适用 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)。 |

## 查看与恢复

1. 在 Actions 中打开 **Back up Shadowrocket rules**。可以查看最近一次执行日志，或选择 **Run workflow** 立即运行。
2. 日志列出两份上游提交编号和校验结果。下载失败、格式异常、分流条数与文件头不符，或单个文件体积较上一版缩小超过 30% 时，本次备份停止，上一版保留。
3. 在仓库的提交历史里选择目标日期，打开 rules 目录并下载需要的文件。只有文件内容变化时才会产生新提交。

## 分流表的上游数据

各表保留原始 `SOURCES` 标注。依照 [SynlenceLab 的来源说明](https://github.com/SynlenceLab/SynlenceRule#数据来源与许可证)，各来源保留各自许可。相关许可文本见 [licenses](licenses/)。

| 标注 | 来源 | 上游标注的许可 |
| --- | --- | --- |
| handmade | [SynlenceRule](https://github.com/SynlenceLab/SynlenceRule) | GPL-3.0 |
| fork | [SynlenceLab/ios_rule_script](https://github.com/SynlenceLab/ios_rule_script) | GPL-2.0 |
| dlc | [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community) | MIT |
| acl4ssr | [ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | CC BY-SA 4.0 |
| loyalsoldier | [Loyalsoldier/surge-rules](https://github.com/Loyalsoldier/surge-rules) | GPL-3.0 |
| quixoticheart | [QuixoticHeart/rule-set](https://github.com/QuixoticHeart/rule-set) | GPL-3.0 |
| fmz200 | [fmz200/wool_scripts](https://github.com/fmz200/wool_scripts) | GPL-3.0 |
| lmfirefly | [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) | 上游未声明 |
