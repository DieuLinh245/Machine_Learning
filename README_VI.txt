PHẦN D DỰ BÁO PM2.5 NGÀY KẾ TIẾP TẠI HÀ NỘI
Ngày bàn giao 28/11/2026. Đọc báo cáo Word và notebook để hiểu kết quả.

DỮ LIỆU THẬT VÀ KẾT QUẢ ĐÃ CHẠY
OpenAQ AirNow station 7441 sensor 21632; ERA5 qua Open-Meteo.
643 mẫu, 477 phát triển và 166 test. Tạo 26 biến, bỏ rolling_3 dư tuyến tính chỉ từ train, còn25 biến ở mô hình cuối.
Chọn bằng CV 5 fold: Lasso.
Test MAE 11.861704, RMSE 16.479002 ug/m3.
Skill RMSE 0.133042; AQI PM2.5 class accuracy 0.548193.

CÁCH CHẠY LẠI
Mở notebook Colab đã bàn giao và chọn Run all. Nếu chưa có thư mục dự án, notebook tìm ZIP trong Drive UTC_Long_Private hoặc yêu cầu tải ZIP lên.
Chạy bằng Python tại thư mục FoML_PartD: python code/part_d.py
Kiểm chứng độc lập: python code/verify_release.py
Các thư viện và phiên bản đã chạy nằm trong requirements.txt. CPU đủ; không cần API key vì dùng bản raw đã lưu.
Để thu thập lại kho OpenAQ, chạy python code/collect_sources.py --out recollected_sources
Lệnh này tải dữ liệu vào thư mục mới và ghi cả lỗi/404; không ghi đè bản dữ liệu dùng cho báo cáo. Chưa chạy lại toàn bộ kho trong lượt bàn giao này.

CÁC THƯ MỤC
inputs: gói nguồn PM2.5 raw và JSON khí tượng nguyên bản.
sources: bằng chứng đối chiếu trực tuyến, 3 tệp OpenAQ đã tải lại, phản hồi khí tượng mới và danh sách nguồn.
code: bộ giải A, tiền xử lý và pipeline D, thu thập lại, kiểm chứng độc lập.
data: lịch giờ/ngày, đặc trưng và nhãn, ngày bị loại, datasheet.
results: mọi điểm CV, tham số, điểm test, từng dự báo, phân tích mùa, độ nhạy, ví dụ và kiểm tra.
models: JSON hệ số, scaler và model card; có thể tái tạo dự báo mà không huấn luyện lại.
figures: 6 hình phân tích D và hình tiền xử lý.

GIỚI HẠN QUAN TRỌNG
Không lấp nhãn trong khoảng thiếu 120 ngày. Dữ liệu trải dài3 năm nhưng không liên tục đủ3 năm.
OpenAQ được lấy qua kho công khai HTTP/S3; không mô tả sai thành lời gọi REST v3 có xác thực.
ERA5 có độ trễ công bố, nên kết quả là hồi cứu. Chưa chứng minh tính khả dụng dữ liệu tại thời điểm phát hành dự báo.
Chỉ tính AQI thông số PM2.5 theo mốc QĐ1459, không công bố VN_AQI đa chất được chứng nhận.
Cờ mùa đốt rơm rạ theo tháng không phải nhãn có cháy từng ngày.
Test không có mùa MAM và không có giai đoạn Tết trong các kỳ đã mã hóa.
Một trạm không đại diện toàn Hà Nội. Các kết quả không có ý nghĩa khẳng định nhân quả hoặc hướng dẫn sức khỏe.

TRUY VẾT
source_verification.json giữ URL, thời điểm và hash; release_manifest.json giữ hash toàn bộ nội dung bàn giao.
Notebook được chạy tuần tự bằng IPython trong môi trường làm việc, chưa chạy trực tiếp trên dịch vụ Colab.
Hỗ trợ AI phải được khai báo theo yêu cầu của học phần; nhóm cần tự giải thích các phép tính.
