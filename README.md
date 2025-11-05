# 💸 工资计算器

每月两笔转账计算器，用于计算 YY 在 15 号应转给巧巧的两笔金额。

## 🚀 在线访问

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://your-app-name.streamlit.app)

## 📋 功能说明

- **第一笔（垫付归还）**：计算 YY 需要归还巧巧的垫付金额
- **第二笔（应存份额）**：计算巧巧当月的应存份额
- **详细解释**：自动展示所有中间计算过程
- **导出记录**：可以下载当月记录为 CSV 文件

## 💻 本地运行

如果想在本地运行：

```bash
# 安装依赖
pip install -r requirements.txt

# 运行应用
streamlit run salary.py
```

然后在浏览器打开 http://localhost:8501

## 📊 使用规则

- **当月总开销** = L + D + C + E
- **当月总收入** = SQ + SY
- **当月存款** = max(0, 总收入 - 总开销)
- **每人应存** = 存款 / 2
- **第一笔** = max(0, (L + D + C + E_pre15) - SQ)
- **第二笔** = 每人应存

其中：
- SQ：巧巧的工资
- SY：YY 的工资
- L：固定生活开支
- D：固定贷款
- C：巧巧的信用卡还款
- E：额外消费
- E_pre15：10-15 号期间的额外消费（可选）

## 🎯 发薪日说明

- 巧巧在每月 **10 号** 发薪
- YY 在每月 **15 号** 发薪
- YY 在 15 号需要转两笔给巧巧

## 📝 技术栈

- Python 3.8+
- Streamlit
- Pandas

## 📄 License

MIT License

