# salary.py
# -*- coding: utf-8 -*-
import math
from datetime import date
import pandas as pd
import io

import streamlit as st

st.set_page_config(page_title="每月两笔转账计算器（给A）", page_icon="💸", layout="centered")

# -----------------------------
# 小工具：金额格式化
# -----------------------------
def yuan(x: float) -> str:
    return f"{x:,.2f}"

def nonneg(x: float) -> float:
    return max(0.0, float(x))

# -----------------------------
# 侧边栏：规则速览
# -----------------------------
with st.sidebar:
    st.markdown("## 规则速览")
    st.markdown(
        """
- 当月总开销：**L + D + C + E**  
- 当月总收入：**SA + SB**  
- 当月存款：**max(0, SA + SB - (L + D + C + E))**  
- **每人应存**：存款 / 2  
- **第一笔（垫付归还）**：max(0, (L + D + C [+ E_pre15]) - SA)  
- **第二笔（巧巧的存款份额）**：每人应存
        """
    )
    st.caption("注：E_pre15 为 巧巧 在 10–15 号间的额外消费（可不填，默认 0）。")

# -----------------------------
# 页面标题
# -----------------------------
st.title("💸 每月两笔转账计算器（给 巧巧 使用）")
st.caption("巧巧 在每月 10 号发薪，YY 在 15 号发薪。计算 YY 在 15 号应转给 巧巧 的两笔金额。")

# -----------------------------
# 月份记录（非必填，仅用于导出/留档）
# -----------------------------
colm1, colm2 = st.columns([1, 1])
with colm1:
    record_month = st.text_input("记录月份（如 2025-11，可选）", value=date.today().strftime("%Y-%m"))
with colm2:
    st.write("")

# -----------------------------
# 输入区域
# -----------------------------
st.subheader("输入当月数据")

c1, c2 = st.columns(2)
with c1:
    SA = nonneg(st.number_input("巧巧 的工资 SQ（元）", value=4600.0, step=100.0))
    L  = nonneg(st.number_input("固定生活开支 L（元）", value=4600.0, step=100.0))
    C  = nonneg(st.number_input("巧巧 的信用卡还款 C（元，可为 0）", value=0.0, step=100.0))
with c2:
    SB = nonneg(st.number_input("YY 的工资 SY（元）", value=12000.0, step=100.0))
    D  = nonneg(st.number_input("固定贷款 D（元）", value=2500.0, step=100.0))
    E  = nonneg(st.number_input("额外消费 E（元，可为 0）", value=0.0, step=100.0))

with st.expander("高级选项（可选）"):
    E_pre15 = nonneg(st.number_input("10–15 号期间的额外消费 E_pre15（元，可为 0）", value=0.0, step=50.0))
    st.caption("若不清楚或不想区分，请保持 0；不影响常规计算。")

# -----------------------------
# 计算逻辑
# -----------------------------
INC = SA + SB
EXP = L + D + C + E
SAV = max(0.0, INC - EXP)          # 当月存款（若赤字为 0）
S_each = SAV / 2.0                 # 每人应存
UP = L + D + C + E_pre15           # A 的优先垫付项（默认不含 E；此处仅含 E_pre15）
T1 = max(0.0, UP - SA)             # 第一笔：垫付归还
T2 = S_each                        # 第二笔：A 的当月应存份额
T_total = T1 + T2

deficit = max(0.0, EXP - INC)      # 赤字展示用（不强制转第三笔）

# -----------------------------
# 结果展示
# -----------------------------
st.subheader("YY 在 15 号应转给 巧巧 的两笔金额")
m1, m2, m3 = st.columns(3)
m1.metric("第一笔：垫付归还", f"¥ {yuan(T1)}")
m2.metric("第二笔：巧巧 的应存份额", f"¥ {yuan(T2)}")
m3.metric("合计（两笔总额）", f"¥ {yuan(T_total)}")

if deficit > 0:
    st.warning(
        f"本月出现赤字 ¥{yuan(deficit)}（总开销 > 总收入），因此第二笔仅按 **max(0, 存款)** 计算，此时可能为 0。"
    )

# -----------------------------
# 解释区（自动生成）
# -----------------------------
with st.expander("查看详细解释 / 审核所有中间量", expanded=True):
    st.markdown(
        f"""
**汇总：**
- 当月总收入 `INC = SQ + SY = {yuan(SA)} + {yuan(SB)} = ¥{yuan(INC)}`
- 当月总开销 `EXP = L + D + C + E = {yuan(L)} + {yuan(D)} + {yuan(C)} + {yuan(E)} = ¥{yuan(EXP)}`
- 当月存款 `SAV = max(0, INC - EXP) = ¥{yuan(SAV)}`
- 每人应存 `S_each = SAV / 2 = ¥{yuan(S_each)}`

**第一笔（垫付归还）：**
- A 的优先垫付项 `UP = L + D + C + E_pre15 = {yuan(L)} + {yuan(D)} + {yuan(C)} + {yuan(E_pre15)} = ¥{yuan(UP)}`
- A 的工资 `SQ = ¥{yuan(SA)}`
- 第一笔 `T1 = max(0, UP - SA) = ¥{yuan(T1)}`

**第二笔（A 的当月应存份额）：**
- `T2 = S_each = ¥{yuan(T2)}`

**B 本月应转总额：**
- `T_total = T1 + T2 = ¥{yuan(T1)} + ¥{yuan(T2)} = ¥{yuan(T_total)}`
        """
    )

# -----------------------------
# 导出 / 记录
# -----------------------------
st.subheader("导出当月记录")
record = {
    "月份": record_month,
    "A_工资_SA": SA,
    "B_工资_SB": SB,
    "生活开支_L": L,
    "贷款_D": D,
    "信用卡_C": C,
    "额外消费_E": E,
    "E_pre15": E_pre15,
    "总收入_INC": INC,
    "总开销_EXP": EXP,
    "当月存款_SAV": SAV,
    "每人应存_S_each": S_each,
    "第一笔_T1_垫付归还": T1,
    "第二笔_T2_存款份额": T2,
    "两笔合计_T_total": T_total,
    "赤字_DEF": deficit,
}

df = pd.DataFrame([record])

# 预览表格
st.dataframe(df, use_container_width=True)

# 下载 CSV
csv_buf = io.StringIO()
df.to_csv(csv_buf, index=False, encoding="utf-8-sig")
st.download_button(
    "下载本月记录（CSV）",
    data=csv_buf.getvalue(),
    file_name=f"结算_{record_month or '本月'}.csv",
    mime="text/csv",
)

st.caption("说明：工具不强制补差，仅提示金额，是否另行转账自行决定。")
