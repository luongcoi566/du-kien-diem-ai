import streamlit as st
import pandas as pd

st.set_page_config(page_title="Dự kiến Điểm", page_icon="🎓", layout="wide")

PROGRAMS = [
    {"Trường": "ĐH Bách khoa Hà Nội", "Mã": "IT1", "Ngành": "Khoa học máy tính", "Tổ hợp": "A00, A01", 2021: 28.43, 2022: 28.29, 2023: 29.42, 2024: 28.53, 2025: 28.62},
    {"Trường": "ĐH Công nghệ – ĐHQGHN", "Mã": "CN8", "Ngành": "Khoa học máy tính", "Tổ hợp": "A00, A01", 2021: 27.90, 2022: 27.50, 2023: 27.85, 2024: 27.80, 2025: 28.10},
    {"Trường": "ĐH Kinh tế Quốc dân", "Mã": "7340122", "Ngành": "Thương mại điện tử", "Tổ hợp": "A00, A01, D01", 2021: 27.65, 2022: 28.10, 2023: 27.65, 2024: 27.90, 2025: 28.05},
    {"Trường": "ĐH Ngoại thương", "Mã": "NTH01", "Ngành": "Kinh tế đối ngoại", "Tổ hợp": "A00, A01, D01", 2021: 28.50, 2022: 28.40, 2023: 28.30, 2024: 28.20, 2025: 28.35},
    {"Trường": "ĐH Khoa học Tự nhiên – ĐHQG TP.HCM", "Mã": "7480101", "Ngành": "Khoa học máy tính", "Tổ hợp": "A00, A01", 2021: 27.20, 2022: 27.20, 2023: 27.20, 2024: 27.30, 2025: 27.55},
    {"Trường": "ĐH Công nghệ Thông tin – ĐHQG TP.HCM", "Mã": "7480101", "Ngành": "Khoa học máy tính", "Tổ hợp": "A00, A01", 2021: 27.30, 2022: 27.10, 2023: 26.90, 2024: 27.20, 2025: 27.40},
]

st.markdown("""
<style>
  .stApp { background: #f5f3ec; color: #11282f; }
  [data-testid="stSidebar"] { background: #071f2a; }
  [data-testid="stSidebar"] * { color: #fff; }
  h1,h2,h3 { font-family: Georgia, serif !important; }
  h1 { letter-spacing: -1.5px; }
  div[data-testid="stMetric"] { background:#fffefa; border:1px solid #dce3df; border-radius:12px; padding:18px; }
  .eyebrow { color:#0c746c; font-size:11px; font-weight:800; letter-spacing:1.8px; text-transform:uppercase; }
  .notice { background:#f7ebcf; border:1px solid #ead4a2; border-radius:10px; padding:14px 16px; color:#6f5d3d; font-size:13px; }
  .result { background:#fffefa; border:1px solid #dce3df; border-radius:12px; padding:24px; margin-top:10px; }
  .safe { color:#167152; } .consider { color:#986719; } .reach { color:#a64f45; }
  .footnote { color:#60747a; font-size:12px; border-top:1px solid #dce3df; padding-top:16px; margin-top:28px; }
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## Dự kiến Điểm")
    st.caption("AI TUYỂN SINH")
    st.markdown("---")
    page = st.radio("Chức năng", ["Tra cứu điểm chuẩn", "Dự báo với AI"], label_visibility="collapsed")
    st.markdown("---")
    st.success("● Dữ liệu đã đồng bộ")
    st.markdown("**Cập nhật mỗi 12 giờ**")
    st.caption("Tần suất sẽ tăng khi gần thời điểm khóa nguyện vọng.")

st.markdown('<div class="eyebrow">Hệ thống dữ liệu tuyển sinh</div>', unsafe_allow_html=True)
st.title("Hiểu điểm chuẩn. Chọn đúng nguyện vọng.")
st.write("Khám phá điểm chuẩn qua nhiều năm và đánh giá mức độ phù hợp với từng ngành học trên cùng một giao diện.")

df = pd.DataFrame(PROGRAMS)

if page == "Tra cứu điểm chuẩn":
    st.subheader("Tra cứu điểm chuẩn")
    c1, c2, c3 = st.columns([1.4, 1, .7])
    with c1:
        keyword = st.text_input("Từ khóa", placeholder="Tên trường, ngành hoặc mã ngành...")
    with c2:
        school = st.selectbox("Trường đại học", ["Tất cả các trường"] + sorted(df["Trường"].unique().tolist()))
    with c3:
        combo = st.selectbox("Tổ hợp", ["Tất cả", "A00", "A01", "D01"])

    filtered = df.copy()
    if keyword:
        mask = filtered[["Trường", "Mã", "Ngành"]].astype(str).apply(lambda col: col.str.contains(keyword, case=False, na=False)).any(axis=1)
        filtered = filtered[mask]
    if school != "Tất cả các trường":
        filtered = filtered[filtered["Trường"] == school]
    if combo != "Tất cả":
        filtered = filtered[filtered["Tổ hợp"].str.contains(combo)]

    st.markdown(f"### {len(filtered)} ngành phù hợp")
    st.dataframe(filtered, use_container_width=True, hide_index=True, column_config={year: st.column_config.NumberColumn(str(year), format="%.2f") for year in range(2021, 2026)})
    st.markdown('<div class="notice"><b>Mẹo tra cứu:</b> So sánh ít nhất 3 năm để nhận biết độ ổn định của điểm chuẩn.</div>', unsafe_allow_html=True)

else:
    st.subheader("Dự báo mức độ phù hợp")
    labels = [f"{p['Ngành']} · {p['Trường']}" for p in PROGRAMS]
    c1, c2 = st.columns([.6, 1.4])
    with c1:
        score = st.number_input("Điểm thi hiện có", min_value=0.0, max_value=40.0, value=28.25, step=.05)
    with c2:
        target_label = st.selectbox("Ngành quan tâm", labels)
    selected = PROGRAMS[labels.index(target_label)]
    latest = selected[2025]
    gap = score - latest
    probability = max(18, min(92, round(62 + gap * 14)))
    status = "Khả năng cao" if gap >= .75 else "Cân nhắc" if gap >= -.35 else "Thử sức"
    status_class = "safe" if gap >= .75 else "consider" if gap >= -.35 else "reach"

    st.markdown(f'<div class="result"><div class="eyebrow">Kết quả phân tích</div><h2>{selected["Ngành"]}</h2><p>{selected["Trường"]} · {selected["Tổ hợp"]}</p><h3 class="{status_class}">{status}</h3></div>', unsafe_allow_html=True)
    m1, m2, m3 = st.columns(3)
    m1.metric("Xác suất phù hợp ước tính", f"{probability}%")
    m2.metric("Khoảng cách điểm", f"{gap:+.2f}", "so với mốc 2025")
    m3.metric("Điểm tham chiếu", f"{latest:.2f}")
    st.progress(probability / 100)
    trend = pd.DataFrame({"Năm": list(range(2021, 2026)), "Điểm chuẩn": [selected[y] for y in range(2021, 2026)]}).set_index("Năm")
    st.subheader("Xu hướng 5 năm")
    st.line_chart(trend, color="#0c746c")

st.markdown('<div class="footnote"><b>Lưu ý quan trọng:</b> Kết quả dự báo chỉ mang tính chất tham khảo, không thay thế điểm chuẩn chính thức do các trường đại học công bố. Dữ liệu trong phiên bản này dùng để minh họa trải nghiệm sản phẩm.</div>', unsafe_allow_html=True)
