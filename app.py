import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

HO_TEN = "Nguyễn Minh Hiền"
MSSV = "045204003582"

#1. Tạo DataFrame
df = pd.DataFrame({
    "Ho_ten": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyen_can": [8, 9, 7, 10, 8, 6, 9, 7, 8, 10],
    "Giua_ky": [7.5, 8, 6, 9, 7, 5, 8.5, 6.5, 7.5, 9],
    "Cuoi_ky": [8, 8, 6.5, 9, 7, 5.5, 8.5, 7, 7.5, 9.5],
})

#2. Tính điểm tổng kết
df["Tong_ket"] = (0.2 * df["Chuyen_can"] + 0.3 * df["Giua_ky"]
                  + 0.5 * df["Cuoi_ky"]).round(2)

#3. Xếp loại
def xep_loai(diem):
    if diem
