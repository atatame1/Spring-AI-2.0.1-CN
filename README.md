# Spring AI 2.0.1 API 文档（中文翻译）

基于 [Spring AI 官方文档](https://docs.spring.io/spring-ai/reference/api/) 翻译的中文版 API 参考文档。

## 使用方法

直接在浏览器中打开任意 `.html` 文件即可查看，例如：

```
打开 doc/index.html → API 概览
打开 doc/chatmodel.html → Chat 模型
打开 doc/tools.html → 工具调用
```

## 页面列表

### 核心 API
| 页面 | 文件 | 说明 |
|---|---|---|
| API 概览 | [index.html](index.html) | 总览 |
| Chat Client API | [chatclient.html](chatclient.html) | 流式 API 客户端 |
| Chat 模型 | [chatmodel.html](chatmodel.html) | Chat 模型接口 |
| Advisors | [advisors.html](advisors.html) | 拦截增强机制 |
| 递归 Advisors | [advisors-recursive.html](advisors-recursive.html) | 递归调用 |
| Prompts | [prompt.html](prompt.html) | 提示词模板 |
| Structured Output | [structured-output.html](structured-output.html) | 结构化输出 |
| Schema 验证 | [structured-output_validation.html](structured-output_validation.html) | 验证与自修正 |
| Provider 原生 | [structured-output_native.html](structured-output_native.html) | 原生结构化输出 |
| Output Converters | [structured-output_converters.html](structured-output_converters.html) | 输出转换器 |
| 多模态 | [multimodality.html](multimodality.html) | 图文多模态 |
| 对话记忆 | [chat-memory.html](chat-memory.html) | Chat Memory |
| 工具调用 | [tools.html](tools.html) | Tool Calling |
| Tool Calling Advisor | [tools_tool-calling-advisor.html](tools_tool-calling-advisor.html) | Advisor 模式 |
| ChatModel 工具调用 | [tools_chatmodel-tool-calling.html](tools_chatmodel-tool-calling.html) | ChatModel 模式 |
| RAG | [retrieval-augmented-generation.html](retrieval-augmented-generation.html) | 检索增强生成 |
| ETL Pipeline | [etl-pipeline.html](etl-pipeline.html) | 文档处理管道 |
| 测试 | [testing.html](testing.html) | 测试支持 |

### Chat 模型
| 页面 | 文件 |
|---|---|
| OpenAI Chat | [chat_openai-chat.html](chat_openai-chat.html) |
| Ollama Chat | [chat_ollama-chat.html](chat_ollama-chat.html) |
| DeepSeek Chat | [chat_deepseek-chat.html](chat_deepseek-chat.html) |

### Embeddings
| 页面 | 文件 |
|---|---|
| Embeddings 概览 | [embeddings.html](embeddings.html) |
| OpenAI Embeddings | [embeddings_openai-embeddings.html](embeddings_openai-embeddings.html) |
| Ollama Embeddings | [embeddings_ollama-embeddings.html](embeddings_ollama-embeddings.html) |

### 向量数据库
| 页面 | 文件 |
|---|---|
| 向量数据库概览 | [vectordbs.html](vectordbs.html) |
| PgVector | [vectordbs_pgvector.html](vectordbs_pgvector.html) |
| Redis 向量库 | [vectordbs_redis.html](vectordbs_redis.html) |
| Chroma | [vectordbs_chroma.html](vectordbs_chroma.html) |

### MCP（Model Context Protocol）
| 页面 | 文件 |
|---|---|
| MCP 概览 | [mcp_mcp-overview.html](mcp_mcp-overview.html) |
| MCP Client Boot Starter | [mcp_mcp-client-boot-starter-docs.html](mcp_mcp-client-boot-starter-docs.html) |

## 功能特性

- ✅ 左侧可折叠导航栏（点击 ▸ 展开/收起，当前页面自动高亮）
- ✅ 右侧目录定位（点击跳转到对应 h2/h3 标题，滚动自动高亮）
- ✅ 代码块黑底白字样式
- ✅ 图片已下载到本地 `img/` 目录
- ✅ 响应式布局（小屏幕自动隐藏侧边栏）

## 目录结构

```
doc/
├── *.html                  ← 最终翻译页面（直接浏览器打开）
├── css/
│   ├── site.css            ← 原版 Spring 文档样式
│   └── custom.css          ← 自定义覆盖样式
├── img/                    ← 文档图片（本地）
├── raw/                    ← 原始英文文章
│   └── split/              ← 拆分的大文件
├── translated/             ← 翻译后的文章
│   └── split/              ← 拆分翻译
├── template.html           ← HTML 模板
├── assemble_final.py       ← 组装脚本
├── fetch_all.py            ← 页面下载脚本
└── README.md               ← 本文件
```

## 重新组装

如果修改了 CSS 或模板，运行以下命令重新生成所有页面：

```bash
cd doc
python assemble_final.py
```


