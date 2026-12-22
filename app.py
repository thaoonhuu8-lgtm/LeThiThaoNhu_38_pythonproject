import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Tiêu đề Web App
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 2. Tạo DataFrame
data = {
    "Ho_va_ten": ["An", "Binh", "Chi", "Dung", "Ha",
                  "Lan", "Minh", "Nam", "Phuc", "Trang"],
    "Chuyen_can": [9, 8, 10, 7, 9, 8, 10, 7, 8, 9],
    "Giua_Ky": [8, 7, 9, 8, 8, 7, 9, 8, 7, 10],
    "Cuoi_Ky": [9, 8, 8, 9, 7, 8, 9, 7, 9, 9]
}

df = pd.DataFrame(data)

# 3. Tính điểm tổng kết
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_Ky"]
    + 0.5 * df["Cuoi_Ky"]
).round(1)

# 4. Xếp loại sinh viên
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 5. Hiển thị bảng điểm
st.subheader("BẢNG ĐIỂM SINH VIÊN")

bang_diem = df.rename(columns={
    "Ho_va_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_Ky": "Giữa kỳ",
    "Cuoi_Ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})

st.dataframe(bang_diem, use_container_width=True)

# 6. Thống kê kết quả
st.subheader("THỐNG KÊ KẾT QUẢ")

diem_tb = df["Tong_ket"].mean()
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"] >= 5).sum()

st.write(f"Điểm trung bình của lớp: {diem_tb:.2f}")
st.write(
    f"Sinh viên cao nhất: {sv_cao_nhat['Ho_va_ten']} "
    f"({sv_cao_nhat['Tong_ket']})"
)
st.write(
    f"Sinh viên thấp nhất: {sv_thap_nhat['Ho_va_ten']} "
    f"({sv_thap_nhat['Tong_ket']})"
)
st.write(f"Số sinh viên đạt: {so_sv_dat}")

# 7. Chọn sinh viên bằng Selectbox
st.subheader("TRA CỨU ĐIỂM SINH VIÊN")

ten_sv = st.selectbox(
    "Chọn sinh viên:",
    df["Ho_va_ten"]
)

sv = df[df["Ho_va_ten"] == ten_sv].iloc[0]

st.write(f"Họ tên: {sv['Ho_va_ten']}")
st.write(f"Điểm chuyên cần: {sv['Chuyen_can']}")
st.write(f"Điểm giữa kỳ: {sv['Giua_Ky']}")
st.write(f"Điểm cuối kỳ: {sv['Cuoi_Ky']}")
st.write(f"Điểm tổng kết: {sv['Tong_ket']}")
st.write(f"Xếp loại: {sv['Xep_loai']}")

# 8. Biểu đồ điểm tổng kết
st.subheader("BIỂU ĐỒ ĐIỂM TỔNG KẾT")

fig, ax = plt.subplots(figsize=(10, 5))

ax.bar(df["Ho_va_ten"], df["Tong_ket"])

ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Họ và tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)

plt.xticks(rotation=45)
plt.tight_layout()

st.pyplot(fig)

# 9. Thông tin người tạo ứng dụng
st.markdown("---")
st.caption("Họ và tên: Lê Thị Thảo Như")
st.caption("MSSV: 044308001995")
