# 按需求选择防护措施

[返回指南](../README.md) · [插件机制](plugin-static.md) · [验证方法](experiments.md)

## 先确认是否受影响

在 Claude Code 中用 `/plugin` 查看已启用的扩展，用 `/hooks` 查看注册动作。如果没有使用这里讨论的插件，无需为它添加开关。检查来自用户、项目和托管策略的配置。企业设备应遵循管理员要求。[命令参考](https://code.claude.com/docs/en/commands) · [设置作用域](https://code.claude.com/docs/en/settings)

<a id="local-rules"></a>
## 保留编辑时的本地规则提醒

如果只希望减少额外模型审查，可以参考下面的 `security-guidance` 2.0.6 配置。它是插件特定的选项组合，其他实现可能不识别。关闭后会失去相应的模型安全复核，建议使用人工评审、本地静态分析或经批准的持续集成服务补足。

1. 在可信位置备份原配置，不要把含有凭据的备份加入 Git。
2. 将下面四个字段合并进适用设置的 `env` 对象，保留原有字段。如果已有 `env`，不要再创建一个同名对象。不要直接用示例覆盖完整设置。
3. 新开会话，用虚构文件验证写入、提交、回复结束以及本地提示。检查主对话仍能工作。
4. 如需恢复，将这四项改回原值。原来不存在的字段可以移除。升级插件后重新验证。

```json
{
  "env": {
    "ENABLE_CODE_SECURITY_REVIEW": "0",
    "ENABLE_STOP_REVIEW": "0",
    "ENABLE_COMMIT_REVIEW": "0",
    "SG_PUSH_SWEEP": "0"
  }
}
```

[下载配置片段](../examples/local-rules.json)

| 设置 | 用途 |
|---|---|
| `ENABLE_CODE_SECURITY_REVIEW` | 模型审查共用开关 |
| `ENABLE_STOP_REVIEW` | 回复结束后的审查 |
| `ENABLE_COMMIT_REVIEW` | 提交审查，也影响推送补审 |
| `SG_PUSH_SWEEP` | 推送时检查此前未审查的变更 |

这些开关有重叠。它们不会阻止主对话接收用户选入的上下文，也不会自动停用依赖安装检查或其他插件。只把 `SG_AGENTIC_COMMIT_REVIEW` 设为零仍可能保留直接模型审查。如果连本地钩子也不希望运行，可在允许的范围内停用相应插件，同时会失去其本地提醒。

## 保留自动审查时

- **减少材料。** 使用不含真实业务数据的工作副本。留意差异中的删除行、未跟踪文件、构建产物和相邻代码。
- **限制读取。** 对敏感资料使用独立账户、文件权限或隔离环境。`.gitignore` 只影响 Git 的部分行为。工具读取权限、插件脚本权限和操作系统权限需要分别检查。[工具权限说明](https://code.claude.com/docs/en/permissions)
- **控制出口。** 分别确认主 CLI、SDK 子进程、插件解释器和其他工具访问的目标。将外部模型流量限制在经批准的端点。需要阻止向 Anthropic 发出请求时，对受控环境采用默认拒绝的出站策略，并逐项验证必要例外。单独封锁一个域名无法覆盖全部请求路径。
- **评估影响。** 针对整个系统拦截 Python、Node、Git 或 SSH 可能中断其他应用。限制更新、网页登录、远程功能和网页预检也会影响相应能力。先在隔离环境验证再决定是否采用。

## 保护日常开发

**终端和远程访问。** 将凭据交给受控的认证机制。让部署工具只返回状态码和必要摘要，避免把完整错误输出、数据库结果或文件正文交给模型。SSH 传输加密和上层工具收集命令输出是两件事。

**记忆。** 可保留代码风格、构建命令和非敏感约定。不要保存真实密钥、生产地址、内部记录及客户数据。定期复核项目指令和自动记忆。[记忆说明](https://code.claude.com/docs/en/memory)

**发现凭据暴露时。** 优先在可信环境中撤销或轮换凭据，检查关联服务和访问记录。仅删除文件无法撤回已发送的副本。[GitHub 凭据处置指南](https://docs.github.com/en/code-security/secret-scanning/working-with-secret-scanning-and-push-protection/remediating-a-leaked-secret)
