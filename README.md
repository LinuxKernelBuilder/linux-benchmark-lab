# linux-benchmark-lab

在同一 runner 上重复测量命令运行时间，输出原始样本、宿主信息和中位数。

运行 `./run.sh --samples 7 -- command arg`。使用 monotonic 高分辨率时钟，先预热一次；每次要求命令成功。JSON 记录架构、内核和 CPU 数量，用于比较同宿主测量。

## 验证

使用 Ubuntu 24.04。运行 `./test.sh` 执行与 PR 相同的验收。查看 Actions 工件 evidence 获取本次日志、摘要或原始测量结果。

项目原创脚本采用 MIT 许可证。外部软件及被处理的文件保留其上游许可证。

CI 同时用 GCC 和 Clang 编译相同 C 源码，各记录七个样本和编译器版本。
