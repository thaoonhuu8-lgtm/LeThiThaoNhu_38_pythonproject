import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# CẤU HÌNH TRANG
st.set_page_config(
    page_title="QUẢN LÝ ĐIỂM SINH VIÊN",
    layout="wide"
)

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 1. TẠO DỮ LIỆU SINH VIÊN
data = {
    "Ho_va_ten": [
        "Nguyễn Văn An",
        "Lê Thanh Bình",
        "Trần Thị Chi",
        "Nguyễn Thanh Dũng",
        "Lê Khánh Hà",
        "Lê Thị Lan",
        "Nguyễn Nhật Minh",
        "Trần Hoài Nam",
        "Lê Văn Phúc",
        "Trần Thị Trang"
    ],
    "Chuyen_can": [8, 9, 9.5, 9.5, 8, 5, 9.6, 8.5, 9.5, 9.0],
    "Giua_Ky": [7.5, 8, 8.5, 9, 7, 4, 8, 4.5, 7.5, 9],
    "Cuoi_Ky": [7.8, 8.2, 8.8, 9.2, 6.8, 4, 8.6, 4.2, 7.2, 9.4]
}

df = pd.DataFrame(data)

# 2. TÍNH ĐIỂM TỔNG KẾT
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_Ky"]
    + 0.5 * df["Cuoi_Ky"]
).round(1)

# 3. XẾP LOẠI SINH VIÊN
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

# 4. BẢNG ĐIỂM SINH VIÊN
st.subheader("1. Bảng điểm sinh viên")

bang_diem = df.rename(columns={
    "Ho_va_ten": "Họ và tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_Ky": "Giữa kỳ",
    "Cuoi_Ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})

st.dataframe(
    bang_diem,
    use_container_width=True,
    hide_index=True
)

# 5. THỐNG KÊ LỚP HỌC
st.subheader("2. Thống kê lớp học")

diem_tb = df["Tong_ket"].mean()
diem_cao_nhat = df["Tong_ket"].max()
diem_thap_nhat = df["Tong_ket"].min()

sv_max = df[df["Tong_ket"] == diem_cao_nhat]
sv_min = df[df["Tong_ket"] == diem_thap_nhat]

so_dat = int((df["Tong_ket"] >= 5.0).sum())

c1, c2 = st.columns(2)

c1.metric("Điểm trung bình lớp", f"{diem_tb:.2f}")
c2.metric("Số sinh viên đạt (≥ 5.0)", f"{so_dat}/10")

st.write(
    "**Sinh viên điểm cao nhất:** "
    + ", ".join(sv_max["Ho_va_ten"].tolist())
    + f" ({diem_cao_nhat:.1f} điểm)"
)

st.write(
    "**Sinh viên điểm thấp nhất:** "
    + ", ".join(sv_min["Ho_va_ten"].tolist())
    + f" ({diem_thap_nhat:.1f} điểm)"
)

# 6. TRA CỨU ĐIỂM TỪNG SINH VIÊN
st.subheader("3. Tra cứu điểm từng sinh viên")

chon_sv = st.selectbox(
    "Chọn sinh viên:",
    df["Ho_va_ten"].tolist()
)

sv = df[df["Ho_va_ten"] == chon_sv].iloc[0]

st.write("**Họ và tên:**", sv["Ho_va_ten"])

c1, c2 = st.columns(2)

c1.metric("Chuyên cần", f"{sv['Chuyen_can']:.1f}")
c2.metric("Giữa kỳ", f"{sv['Giua_Ky']:.1f}")

c3, c4 = st.columns(2)

c3.metric("Cuối kỳ", f"{sv['Cuoi_Ky']:.1f}")
c4.metric("Tổng kết", f"{sv['Tong_ket']:.1f}")

st.write(f"**Xếp loại:** {sv['Xep_loai']}")

# 7. BIỂU ĐỒ ĐIỂM TỔNG KẾT
st.subheader("4. Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 6))

bars = ax.barh(
    df["Ho_va_ten"],
    df["Tong_ket"],
    color="#4A90E2"
)

ax.set_title(
    "DIEM TONG KET CUA 10 SINH VIEN",
    fontsize=14,
    fontweight="bold"
)

ax.set_xlabel("Diem tong ket")
ax.set_ylabel("Ho va ten")
ax.set_xlim(0, 10)

for bar, diem in zip(bars, df["Tong_ket"]):
    ax.text(
        diem + 0.1,
        bar.get_y() + bar.get_height() / 2,
        f"{diem:.1f}",
        va="center"
    )

plt.tight_layout()
st.pyplot(fig)

# 8. THÔNG TIN NGƯỜI TẠO
st.markdown("---")
st.caption("Thực hiện bởi: Lê Thị Thảo Như - MSSV: 044308001995 - Lớp: AI79")
