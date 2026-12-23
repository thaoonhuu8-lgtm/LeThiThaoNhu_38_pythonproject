import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Cấu hình trang
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")

# 1. Tiêu đề Web App
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 2. Tạo DataFrame gồm 10 sinh viên
data = {
    "Ho_ten": ["An", "Bình", "Chi", "Dũng", "Hà",
               "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyen_can": [8, 9, 9.5, 9.5, 8, 7, 9, 6, 8.5, 9.5],
    "Giua_ky": [7.5, 8, 8.5, 9, 7, 5, 8, 4.5, 7.5, 9],
    "Cuoi_ky": [7.8, 8.2, 8.8, 9.2, 6.8, 4.8, 8.6, 4.2, 7.2, 9.4]
}

df = pd.DataFrame(data)

# 3. Tính điểm tổng kết theo công thức 20% - 30% - 50%
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(2)

# 4. Xếp loại sinh viên
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 5. Hiển thị bảng điểm
st.subheader("Bảng điểm sinh viên")
bang_diem = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})
st.dataframe(bang_diem, hide_index=True, use_container_width=True)

# 6. Thống kê kết quả
st.subheader("Thống kê kết quả")
diem_tb = df["Tong_ket"].mean()
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = int((df["Tong_ket"] >= 5).sum())

c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
c2.metric("Cao nhất", f"{sv_cao_nhat['Tong_ket']:.2f}",
          sv_cao_nhat["Ho_ten"])
c3.metric("Thấp nhất", f"{sv_thap_nhat['Tong_ket']:.2f}",
          sv_thap_nhat["Ho_ten"])
c4.metric("Số SV đạt", f"{so_sv_dat}/10")

# 7. Tra cứu sinh viên bằng Selectbox
st.subheader("Tra cứu sinh viên")
ten_sv = st.selectbox("Chọn sinh viên:", df["Ho_ten"])
sv = df.loc[df["Ho_ten"] == ten_sv].iloc[0]

st.write(
    f"Chuyên cần: **{sv['Chuyen_can']:g}** | "
    f"Giữa kỳ: **{sv['Giua_ky']:g}** | "
    f"Cuối kỳ: **{sv['Cuoi_ky']:g}** | "
    f"Tổng kết: **{sv['Tong_ket']:.2f}** | "
    f"Xếp loại: **{sv['Xep_loai']}**"
)

# 8. Biểu đồ cột điểm tổng kết của 10 sinh viên
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 4.5))
bars = ax.bar(df["Ho_ten"], df["Tong_ket"])
ax.bar_label(bars, fmt="%.2f", padding=3, fontsize=9)
ax.set_title("Điểm tổng kết 10 sinh viên")
ax.set_xlabel("Sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
ax.grid(axis="y", alpha=0.2)
ax.set_axisbelow(True)
plt.xticks(rotation=0)
plt.tight_layout()
st.pyplot(fig, use_container_width=True)
plt.close(fig)

# 9. Thông tin người tạo ứng dụng
st.caption("Người tạo: Lê Thị Thảo Như - MSSV: 044308001995 - Lớp: AI79")
