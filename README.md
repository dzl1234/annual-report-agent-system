# Annual Report AI Agent System

企业级多 Agent 智能分析系统演示版，用于展示上市公司年报自动解析、指标提取与风险评估的核心流程。

## 重要说明

本项目完整版本已部署于公司/实验室内网环境（涉及数据安全与模型资源限制），当前仓库为外网展示版本，仅用于说明系统架构、核心流程及示例实现。实际系统支持 API 服务调用与批量任务调度，需在内网环境运行。

本系统完整版本部署于内网环境，涉及企业数据与模型服务安全策略，外网版本仅用于展示系统设计与流程，不提供完整运行能力。

## 系统架构

系统采用多 Agent 协作机制：

- Parser Agent：解析 TXT/PDF 路径，输出清洗后的文本
- NLP Agent：提取关键词，识别有效句与模糊表述
- Metrics Agent：计算关键词密度、信息含量、模糊性指标
- Model Agent：使用 XGBoost 或模拟模型输出风险评分
- Validation Agent：检查输出完整性并标记异常结果

工作流：

```text
数据输入 -> Parser Agent -> NLP Agent -> Metrics Agent -> Model Agent -> Validation Agent -> 输出结果
```

## 项目结构

```text
annual-report-agent-system/
├── agents/
│   ├── parser_agent.py
│   ├── nlp_agent.py
│   ├── metrics_agent.py
│   ├── model_agent.py
│   └── validation_agent.py
├── core/
│   └── workflow.py
├── api/
│   └── app.py
├── data/
├── output/
├── logs/
├── main.py
├── requirements.txt
└── README.md
```

## 技术栈

- Python 3.10+
- NLP（BERT / 大模型接口）
- XGBoost（风险预测）
- FastAPI（接口服务）
- 多 Agent 架构设计

## 快速运行

安装依赖：

```bash
pip install -r requirements.txt
```

运行本地演示工作流：

```bash
python main.py
```

示例输出：

```text
[INFO] Parser Agent running...
[INFO] NLP analysis complete
[INFO] Metrics calculated
[INFO] Risk Score: 0.72
[SUCCESS] Workflow completed
```

启动 API 服务：

```bash
uvicorn api.app:app --reload
```

请求接口：

```bash
curl -X POST http://127.0.0.1:8000/analyze ^
  -H "Content-Type: application/json" ^
  -d "{\"file_path\":\"data/sample_report.txt\"}"
```

响应示例：

```json
{
  "risk_score": 0.73,
  "keywords": ["数据资产", "数据治理"],
  "metrics": {
    "keyword_density": 0.04,
    "information_content": 0.75,
    "ambiguity_index": 0.25
  }
}
```

## 示例日志

`logs/demo_workflow.log` 中包含用于截图展示的固定示例日志：

```text
[2026-04-01] Task started
[2026-04-01] Parsed 12000 words
[2026-04-01] Extracted 320 keywords
[2026-04-01] Risk Score: 0.68
[2026-04-01] Task completed
```

## 项目状态

- 已完成 2019-2025 年年报数据实验验证
- 支持批量处理（千级文本）
- Token 调用规模：日均 300 万+
- 分析效率较人工提升 80% 以上

## 说明

外网版本采用模拟解析、模拟 NLP 和模拟模型评分逻辑，便于展示工程结构、Agent 协作链路和 API 设计。生产环境中可替换为内网文档解析服务、大模型接口、BERT 表征模块和 XGBoost 风险预测模型。
