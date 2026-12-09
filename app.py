from pathlib import Path
import json

import pandas as pd
import streamlit as st


st.set_page_config(page_title="波兰少儿英语竞品监测", layout="wide")
data = json.loads(Path(__file__).with_name("public_data.json").read_text(encoding="utf-8"))
platforms = ["Instagram", "YouTube", "Facebook", "TikTok"]
brand_names = [row[0] for row in data["brands"]]

st.title("波兰少儿英语竞品监测")
st.caption(f"公开来源版 · 核查日 {data['checked']} · 主监测 Novakid Polska")

columns = st.columns(3)
columns[0].metric("监测平台", len(platforms))
columns[1].metric("品牌与候选", len(brand_names))
columns[2].metric("公开内容与线索", len(data["observations"]))

filter_brand, filter_platform = st.columns(2)
brand = filter_brand.selectbox("品牌", ["全部品牌", *brand_names])
platform = filter_platform.selectbox("平台", ["全部平台", *platforms])


def matches(row):
    return (brand == "全部品牌" or row[0] == brand) and (platform == "全部平台" or row[1] == platform)


def table(rows, fields, link_fields):
    links = {field: st.column_config.LinkColumn(field, display_text=label)
             for field, label in link_fields.items()}
    st.dataframe(pd.DataFrame(rows, columns=fields), hide_index=True, width="stretch",
                 column_config=links)


st.subheader("波兰品牌与课程")
table([row for row in data["brands"] if brand in ("全部品牌", row[0])],
      ["品牌", "监测角色", "波兰市场产品", "官网"], {"官网": "打开官网"})

st.subheader("四平台账号")
accounts = list(filter(matches, data["accounts"]))
if accounts:
    table(accounts, ["品牌", "平台", "账号", "核查状态", "入口", "证据"],
          {"入口": "打开账号", "证据": "查看依据"})
else:
    st.info("当前筛选尚无可追溯的波兰账号入口。")

st.subheader("内容与活动线索")
st.caption("历史活动和视频按来源标注。待核原帖保留链接，日期与互动指标待补。")
observations = list(filter(matches, data["observations"]))
if observations:
    table(observations, ["品牌", "平台", "记录类型", "发布日期或来源时间", "公开观察", "证据"],
          {"证据": "打开原帖或公告"})
else:
    st.info("当前筛选尚无可追溯的内容记录。")

st.subheader("广告资料库")
for label, url in data["ads"]:
    st.markdown(f"- [{label}]({url})")
st.caption("公开快照。广告资料库入口用于复核广告日期、素材和市场，当前未取得可公开的逐条广告数据。")
