import numpy as np


def tinh_tan_so_ky_vong(bang_quan_sat):
    f_o = np.array(bang_quan_sat)
    tong_hang = f_o.sum(axis=1)
    tong_cot = f_o.sum(axis=0)
    tong_chung = f_o.sum()
    f_e = np.zeros(f_o.shape)
    for i in range(f_o.shape[0]):
        for j in range(f_o.shape[1]):
            f_e[i, j] = (tong_hang[i] * tong_cot[j]) / tong_chung
    return f_e


def tinh_chi_square_thuc_te(bang_quan_sat, bang_ky_vong):
    f_o = np.array(bang_quan_sat)
    f_e = np.array(bang_ky_vong)
    chi_square_stat = np.sum(((f_o - f_e) ** 2) / f_e)
    return chi_square_stat
data_bang = [
    [0, 1],
    [0, 3],
    [6, 2],
    [12, 10],
    [5, 11]
]
tan_so_ky_vong = tinh_tan_so_ky_vong(data_bang)
print("--- TẦN SỐ KỲ VỌNG (f_e) TÍNH ĐƯỢC ---")
print(tan_so_ky_vong)
print("-" * 30)
chi_square_test = tinh_chi_square_thuc_te(data_bang, tan_so_ky_vong)
print(f"Giá trị Chi-square thực tế (χ²_test) là: {chi_square_test:.4f}")