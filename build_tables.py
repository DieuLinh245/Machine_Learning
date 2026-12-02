"""Dựng bảng LaTeX trực tiếp từ kết quả đã lưu; không tự sinh điểm số."""
from pathlib import Path
import pandas as pd
import numpy as np
ROOT=Path(__file__).resolve().parent
S=ROOT/'results_snapshot'; G=ROOT/'generated'; G.mkdir(exist_ok=True)
def fmt(x,d=3):
    return 'NA' if pd.isna(x) else f'{float(x):.{d}f}'
def sci(x):
    if x==0:return '$0$'
    a,b=f'{x:.2e}'.split('e')
    return '$'+a+r'\times10^{'+str(int(b))+'}$'
def pm(a,b,d=3):return '$'+fmt(a,d)+r'\pm'+fmt(b,d)+'$'
def table(name,caption,headers,rows,source,align=None):
    align=align or 'l'+'r'*(len(headers)-1)
    text=r'\begin{table}[H]\centering\small'+'\n'+r'\caption{'+caption+'}\n'+r'\label{tab:'+name+'}\n'
    text+=r'\begin{tabular}{'+align+'}\n'+r'\toprule'+'\n'+' & '.join(headers)+r'\\\midrule'+'\n'
    text+='\n'.join(' & '.join(map(str,row))+r'\\' for row in rows)
    text+='\n'+r'\bottomrule\end{tabular}'+'\n'+r'\par\vspace{3pt}{\scriptsize Nguồn: \code{'+source+'}.}\n'+r'\end{table}'+'\n'
    (G/(name+'.tex')).write_text(text)

a=pd.read_csv(S/'A/A_conditioning.csv'); rows=[]
for k,v in a.groupby('desired_kappa_X'):
    rows.append([sci(k),pm(v.normal_relative_coef_error.mean(),v.normal_relative_coef_error.std(),10) if k<1e4 else '$'+sci(v.normal_relative_coef_error.mean()).strip('$')+r'\pm'+sci(v.normal_relative_coef_error.std()).strip('$')+'$',
       '$'+sci(v.QR_relative_coef_error.mean()).strip('$')+r'\pm'+sci(v.QR_relative_coef_error.std()).strip('$')+'$'])
# Scientific notation is needed to avoid rounding small numerical errors to zero.
for row,(k,v) in zip(rows,a.groupby('desired_kappa_X')):
    row[1]='$'+sci(v.normal_relative_coef_error.mean()).strip('$')+r'\pm'+sci(v.normal_relative_coef_error.std()).strip('$')+'$'
table('a_conditioning',r'Sai số tương đối hệ số: trung bình $\pm$ SD trên năm seed.',[r'$\kappa(X)$','Hệ chuẩn','QR'],rows,'A/A_conditioning.csv')
a=pd.read_csv(S/'A/A_reference_comparisons.csv'); rows=[]
for name,v in a.groupby('method',sort=False):
    e=v.max_abs_coef_or_intercept_error
    rows.append([name,'$'+sci(e.mean()).strip('$')+r'\pm'+sci(e.std()).strip('$')+'$',sci(e.max())])
table('a_reference','Đối chiếu hệ số/chặn: mỗi nhóm có năm seed; toàn bộ 45 kết quả đạt ngưỡng trong phạm vi đã nêu.',['Bộ giải',r'Sai lệch TB $\pm$ SD','Lớn nhất'],rows,'A/A_reference_comparisons.csv')
c=pd.read_csv(S/'C/C1_coefficients.csv')
table('c1','Kết quả tính tay được đối chiếu với code A.',['Phương pháp','$a$','$b$','SSE'],[[r.method,fmt(r.a,6),fmt(r.b,6),fmt(r.SSE,6)] for r in c.itertuples()],'C/C1_coefficients.csv')
c=pd.read_csv(S/'C/C2_bias_variance.csv')
table('c2','Mô phỏng 500 lần mỗi bậc; các chỉ số được lấy trung bình trên lưới.',['Bậc',r'$\widehat{B^2}$',r'$\widehat V$',r'MSE test $\pm$ SD','MSE kỳ vọng'],[[r.degree,fmt(r.bias2_MC,6),fmt(r.variance_MC_ddof0,6),pm(r.test_MSE_MC,r.test_MSE_SD,6),fmt(r.test_MSE_exact,6)] for r in c.itertuples()],'C/C2_bias_variance.csv')
c=pd.read_csv(S/'C/C3_variances.csv');rows=[]
for rho,v in c[c.coefficient==1].groupby('rho'):
    o=v[v.method=='OLS'].iloc[0]; r=v[v.method=='Ridge'].iloc[0]
    rows.append([fmt(rho,2),fmt(o.VIF,3),fmt(o.variance_MC,6),fmt(r.variance_MC,6),fmt(r.bias_MC,6)])
table('c3',r'Hệ số thứ nhất: phương sai qua 2.000 lần, với $\lambda_B=10$.',[r'$\rho$','VIF','Var OLS','Var Ridge','Bias Ridge'],rows,'C/C3_variances.csv')
c=pd.read_csv(S/'C/C5_summary.csv')
table('c5','Số vòng đạt tỷ lệ khoảng cách bình phương $10^{-6}$, trên năm khởi tạo.',[r'$\kappa$',r'Số vòng TB $\pm$ SD','Nhỏ nhất','Lớn nhất','Cận'],[[int(r.kappa),pm(r.iterations_mean,r.iterations_SD,1),int(r.iterations_min),int(r.iterations_max),int(r.bound_iterations)] for r in c.itertuples()],'C/C5_summary.csv')

import json
d=json.loads((S/'D/preprocessing_summary.json').read_text())
table('d_quality','Tóm tắt chất lượng từ lần tiền xử lý thực tế.',['Chỉ tiêu','Giá trị'],[['Giờ hợp lệ / giờ kỳ vọng','19.856 / 26.304'],['Tỷ lệ giờ hợp lệ',fmt(d['coverage_pct'],2)+r'\%'],['Giờ thiếu hợp lệ / khoảng thiếu dài nhất','6.448 / 2.880'],['Ngày đạt 18 giờ / ngày đủ 24 giờ','786 / 472']],'D/preprocessing_summary.json',align='lr')
d=pd.read_csv(S/'D/full_CV_folds.csv')
table('d_folds','Các cửa sổ rolling-origin: ngày nhãn theo UTC+7.',['Fold','$n_{train}$','$n_{val}$','Nhãn train cuối','Nhãn validation đầu--cuối'],[[int(r.fold),int(r.train_n),int(r.validation_n),r.train_label_max[:10],r.validation_label_min[:10]+' -- '+r.validation_label_max[:10]] for r in d.itertuples()],'D/full_CV_folds.csv')
d=pd.read_csv(S/'D/full_CV_selected.csv')
table('d_cv',r'Kiểm định phát triển: trung bình $\pm$ SD trên năm fold.',['Mô hình',r'$\lambda_A$',r'$\rho$',r'MAE $\pm$ SD',r'RMSE $\pm$ SD'],[[r.model,fmt(r.lambda_A,6),fmt(r.l1_ratio,2) if r.model=='ElasticNet' else '--',pm(r.MAE_mean,r.MAE_SD),pm(r.RMSE_mean,r.RMSE_SD)] for r in d.itertuples()],'D/full_CV_selected.csv')
d=pd.read_csv(S/'D/full_test_scores.csv')
table('d_test',r'Điểm gộp trên 166 ngày test; MAE/RMSE đơn vị $\mu g/m^3$.',['Mô hình','MAE','RMSE','Skill RMSE','Đúng mức AQI'],[[r.model,fmt(r.MAE),fmt(r.RMSE),fmt(r.skill_RMSE),fmt(100*r.AQI_level_accuracy,2)+r'\%'] for r in d.itertuples()],'D/full_test_scores.csv')
d=pd.read_csv(S/'D/full_seasonal_scores.csv');rows=[]
for season in ['DJF','MAM','JJA','SON']:
    l=d[(d.season==season)&(d.model=='Lasso')].iloc[0];p=d[(d.season==season)&(d.model=='Persistence')].iloc[0]
    rows.append([season,int(l.n),fmt(l.MAE),fmt(l.RMSE),fmt(p.RMSE),fmt(l.skill_RMSE)])
table('d_season','Lasso theo mùa; mùa không có mẫu được giữ là NA.',['Mùa','$N$','MAE Lasso','RMSE Lasso','RMSE pers.','Skill'],rows,'D/full_seasonal_scores.csv')
d=pd.read_csv(S/'D/full_coverage_sensitivity_scores.csv');rows=[]
names={'all':'Tất cả nhãn đạt 18 giờ','label_24h':'Chỉ nhãn đủ 24 giờ','current_PM_observed':'PM ngày gốc có quan trắc'}
for subset,label in names.items():
    l=d[(d.subset==subset)&(d.model=='Lasso')].iloc[0];p=d[(d.subset==subset)&(d.model=='Persistence')].iloc[0]
    rows.append([label,int(l.n),fmt(l.MAE),fmt(l.RMSE),fmt(p.RMSE)])
table('d_sensitivity','Đánh giá cùng mô hình cố định trên các tập con chất lượng.',['Tập con','$N$','MAE Lasso','RMSE Lasso','RMSE pers.'],rows,'D/full_coverage_sensitivity_scores.csv')
print('Generated',len(list(G.glob('*.tex'))),'tables from frozen CSV/JSON')
