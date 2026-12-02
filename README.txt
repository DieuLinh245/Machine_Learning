FOML DE TAI 1 — TIEN XU LY VA PHAN A
Ngày bàn giao: 27/11/2026

ĐỌC VÀ CHẠY THEO THỨ TỰ
1. Đọc reports/01_Bao_cao_tien_xu_ly_PM25.docx (9 trang).
2. Mở 01_Tien_xu_ly_PM25_Colab.ipynb trong Drive, chọn Run all.
3. Đọc reports/02_Bao_cao_Phan_A_Hoi_quy.docx (14 trang).
4. Mở 02_Phan_A_Hoi_quy_Colab.ipynb, chọn Run all.

THƯ MỤC DRIVE
UTC_Long_Private/UTC_FoML_Private/FoML_Preprocessing_PartA_20261127
Hai notebook, hai file Word và FoML_Data_Code_20261127.zip được đặt tại đó.
Notebook tự giải nén gói ZIP vào đúng thư mục này nếu chưa có inputs/.
Cho phép kết nối Drive khi Colab hỏi. Sửa BASE nếu di chuyển thư mục.
Không cần GPU hoặc API key để chạy lại từ các dữ liệu nguồn đã lưu.

DỮ LIỆU MỚI
data/daily_full_calendar.csv: toàn bộ 1.096 ngày, số giờ thật, cờ chất lượng,
  PM2.5 quan trắc, đặc trưng được điền, AQI thông số và khí tượng.
data/model_ready_unscaled.csv: 643 mẫu, 24 đặc trưng, nhãn ngày kế tiếp.
data/feature_columns.json: danh sách cột được phép dùng làm X.
  Không dùng target_pm25, target_aqi_pm25, target_valid_hours hay split làm X.
data/pm25_hourly_audit.csv: 26.304 giờ, giữ lịch đủ và dấu vết nguồn.
data/quarantined_rows.csv: 4.530 giá trị âm được cách ly.
data/missing_hour_runs.csv: khoảng thiếu số đo hợp lệ.
results/preprocessing_summary.json: thống kê và các kiểm tra tính đúng.

PHẦN A
code/part_a.py: các bộ giải NumPy tự cài và hàm thí nghiệm đối chứng.
results/A_reference_comparisons.csv: 45 kết quả tổng hợp trên 5 seed.
results/A_coordinate_paths.csv: nghiệm, KKT, số vòng warm/cold ở từng lambda.
results/A_SGD_noisy.csv: sai số SGD thuần trên dữ liệu có nhiễu, giữ nguyên.
results/A_rolling_cv_*.csv: kiểm định chéo nội bộ train theo thời gian.
results/notebook_verification.json: 22 code cell đã chạy tuần tự thành công.

GIỚI HẠN PHẢI NÓI ĐÚNG
- Có cửa sổ ba năm nhưng thiếu số đo; khoảng mất dài nhất 120 ngày.
- Ngưỡng 18 giờ/ngày là lựa chọn nghiên cứu. Bản đủ 24 giờ được giữ riêng.
- Chỉ điền đặc trưng quá khứ tối đa 2 ngày; không điền nhãn đánh giá.
- ERA5 là khí tượng tái phân tích lịch sử, kết quả với nó là đánh giá hồi cứu.
- AQI là AQI thông số PM2.5 nghiên cứu; không phải công bố chính thức.
- SGD thuần chỉ đạt kiểm thử hệ số 1e-6 ở bộ không nhiễu. Trên bộ có nhiễu,
  báo cáo sai số thực tế. Biến thể SVRG được ghi riêng, không đánh tráo kết quả.
- CV PM2.5 trong A không phải kết quả test hoặc thay cho phần D.
- Chưa làm phần B, C và đánh giá hoàn chỉnh phần D trong gói này.

KHẢ NĂNG TÁI LẬP
Dữ liệu gốc nằm trong inputs/. Mã nguồn và notebook có cùng thuật toán.
requirements_verified.txt ghi các phiên bản kiểm tra. Các cell đã thực thi
tuần tự trong Python/IPython; chưa chạy trong phiên Google Colab của người dùng.
code/verify_notebooks.py có thể tái kiểm tra notebook tại môi trường Python.
code/make_reports.py và code/render_equations.js tạo lại báo cáo và công thức.
Để dựng công thức cần mathjax-full và sharp trong môi trường Node.js.
Để chạy thuật toán trên Colab thường không cần cài thêm thư viện.

KHAI BÁO AI
Có ChatGPT hỗ trợ mã, dẫn xuất, kiểm chứng và báo cáo. Khai báo phạm vi hỗ trợ
theo đề bài và tự kiểm tra, giải thích được nội dung trước khi nộp.
