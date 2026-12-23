import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Cấu hình trang
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")

# 1. Hiển thị tiêu đề
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 2. Tạo dữ liệu & tính toán
data = {
    'Họ tên': ['An', 'Bình', 'Chi', 'Dũng', 'Hà', 'Lan', 'Minh', 'Nam', 'Phúc', 'Trang'],
    'Chuyên cần': [8.0, 9.0, 7.0, 9.5, 8.0, 6.5, 9.0, 7.5, 8.0, 10.0],
    'Giữa kỳ': [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 6.5, 7.5, 9.0],
    'Cuối kỳ': [8.0, 8.0, 6.5, 9.0, 7.0, 6.0, 8.5, 7.0, 7.5, 9.5]
}
df = pd.DataFrame(data)
df['Tổng kết'] = (0.2 * df['Chuyên cần'] + 0.3 * df['Giữa kỳ'] + 0.5 * df['Cuối kỳ']).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return 'Giỏi'
    elif diem >= 7.0:
        return 'Khá'
    elif diem >= 5.0:
        return 'Trung bình'
    else:
        return 'Yếu'

df['Xếp loại'] = df['Tổng kết'].apply(xep_loai)

# 3. Hiển thị bảng điểm
st.subheader("1. Bảng điểm tổng hợp của lớp")
st.dataframe(df, use_container_width=True, hide_index=True)

# 4. Hiển thị thống kê
st.subheader("2. Thống kê kết quả học tập")
diem_tb = df['Tổng kết'].mean()
sv_max = df.loc[df['Tổng kết'].idxmax()]
sv_min = df.loc[df['Tổng kết'].idxmin()]
so_dat = (df['Tổng kết'] >= 5.0).sum()

col1, col2 = st.columns(2)
with col1:
    st.metric("Điểm trung bình cả lớp", f"{diem_tb:.2f}")
    st.success(f"**Cao nhất:** {sv_max['Họ tên']} ({sv_max['Tổng kết']} điểm)")
with col2:
    st.metric("Số sinh viên đạt (≥ 5.0)", f"{so_dat} / {len(df)} SV")
    st.error(f"**Thấp nhất:** {sv_min['Họ tên']} ({sv_min['Tổng kết']} điểm)")

# 5. Danh sách xổ xuống (Selectbox) tra cứu sinh viên
st.subheader("3. Tra cứu điểm từng sinh viên")
selected_sv = st.selectbox("Chọn sinh viên cần xem chi tiết:", df['Họ tên'])

info_sv = df[df['Họ tên'] == selected_sv].iloc[0]
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", info_sv['Chuyên cần'])
c2.metric("Giữa kỳ", info_sv['Giữa kỳ'])
c3.metric("Cuối kỳ", info_sv['Cuối kỳ'])
c4.metric("Tổng kết", info_sv['Tổng kết'])
c5.metric("Xếp loại", info_sv['Xếp loại'])

# 6. Hiển thị biểu đồ cột
st.subheader("4. Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 4.5))
df_plot = df.iloc[::-1]
bars = ax.barh(df_plot['Họ tên'], df_plot['Tổng kết'], color='#4A89F3', height=0.6)

ax.set_title('Điểm tổng kết của 10 sinh viên', fontsize=12, fontweight='bold')
ax.set_xlabel('Điểm tổng kết')
ax.set_ylabel('Sinh viên')
ax.set_xlim(0, 10.5)
ax.grid(axis='x', linestyle='--', alpha=0.5)

for bar in bars:
    w = bar.get_width()
    ax.text(w + 0.15, bar.get_y() + bar.get_height()/2, f'{w}', va='center', fontsize=9)

plt.tight_layout()
st.pyplot(fig)

# 7. Chân trang thông tin sinh viên thực hiện (cỡ chữ nhỏ)
st.markdown("---")
st.caption("Người thực hiện: Phan Thị Minh Tuyết- MSSV: 082308001596")
