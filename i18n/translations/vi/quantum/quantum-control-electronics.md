# Điện tử điều khiển lượng tử

> **Domain:** quantum | **Difficulty:** journeyman | **Safety:** green

*Chỉ là tài liệu tham khảo. Hãy kiểm chứng thông tin này với nguồn gốc và chuyên gia có chứng chỉ trước khi hành động. Mục này không phải là nguồn thông tin duy nhất.*

## Overview

Các qubit siêu dẫn được điều khiển bằng xung vi sóng có dạng xác định, và điện tử điều khiển là phần tạo ra các xung đó. Mục này giúp người đọc theo dõi đường truyền tín hiệu từ một lệnh số đến một xung ở tần số qubit, và gọi tên giai đoạn mà từng thành phần phần cứng thuộc về. NIST báo cáo năm 2023 độ chính xác (fidelity) của cổng một qubit trên 99.5%, bị giới hạn bởi tính kết hợp (coherence) của qubit, với các xung điều khiển đến từ mạch số siêu dẫn.

## Prerequisites

- Hiểu biết cơ bản về sóng sin, biên độ và pha của nó.
- Khái niệm qubit như một hệ lượng tử hai mức.

## Materials & Tools

Không có. Mục này mô tả các nguyên lý và không đưa ra bước chế tạo, đấu dây hay vận hành nào. Các thiết bị được nêu trong phần Procedure là bộ tạo dạng sóng tùy ý (AWG) và nguồn vi sóng cung cấp tần số sóng mang.

## Procedure

1. Bắt đầu từ một lệnh số. Bộ xử lý chủ gửi một tín hiệu số hoặc một chuỗi bit đến lớp điều khiển và đo lường.
2. Chuyển tín hiệu số thành dạng sóng điều khiển. Lớp điều khiển và đo lường biến các tín hiệu số thành tín hiệu điều khiển tương tự hoặc dạng sóng.
3. Xây dựng đường bao của dạng sóng. AWG định nghĩa dạng sóng dưới dạng các điểm mốc: các giá trị điện áp mục tiêu tại những thời điểm cố định. Nó nhảy giữa các điểm hoặc nội suy giữa chúng.
4. Thêm sóng mang. Tần số tối đa của AWG thường chỉ vài gigahertz, trong khi qubit siêu dẫn hoạt động ở tần số vi sóng. Hai sóng sin lệch pha 90 độ, mỗi sóng được điều biên theo dữ liệu I và Q rồi cộng lại, cho phép tạo mọi biên độ và pha ở tần số sóng mang.
5. Gửi xung đến qubit qua một bộ cộng hưởng. Xung đi qua một bộ cộng hưởng vi sóng ghép điện dung với qubit. Bộ cộng hưởng được lệch tần so với qubit.
6. Áp dụng tín hiệu kích thích trong một khoảng thời gian xác định. Sự tiến hóa tự nhiên của qubit dưới tác dụng kích thích sẽ thực hiện một cổng một qubit khi hết khoảng thời gian đó.
7. Giữ nhiều kênh đồng bộ. Một AWG đa kênh có thể chạy các kênh với độ lệch pha được kiểm soát chính xác.
8. Đọc trạng thái qubit bằng phép đo lượng tử. Mục này không mô tả cách phần cứng đọc được chế tạo.
9. Kiểm tra đầu ra. Một AWG có thể cấp nguồn cho thiết bị đang thử nghiệm và phân tích kết quả để xác nhận hoạt động đúng hoặc tìm lỗi. Hãy áp dụng cùng việc kiểm tra cho chuỗi điều khiển: nếu đầu ra đo được không khớp với dạng sóng dự kiến, hãy dừng lại và tìm lỗi trước khi chạy qubit.

## Safety Notes

- Các tầng làm lạnh sâu: qubit siêu dẫn được làm lạnh xuống thấp hơn nhiệt độ phòng rất nhiều. Chương trình của NIST mô tả một qubit gắn trên tầng 10 mK. Chỉ nhân viên được đào tạo mới vận hành buồng làm lạnh (cryostat), theo quy trình của nhà sản xuất.
- Phần cứng điều khiển vi sóng: mục này không đưa ra các bước đấu dây, cấp nguồn hay vận hành. Không chế tạo hoặc cấp nguồn cho thiết bị điều khiển dựa trên mục này.
- Năng lực: làm việc với phần cứng làm lạnh sâu hoặc vi sóng đòi hỏi đào tạo và giám sát mà mục này không cung cấp.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Superconducting quantum computing (CC-BY-SA-4.0, en)
- Arbitrary waveform generator (CC-BY-SA-4.0, en)
- In-phase and quadrature components (CC-BY-SA-4.0, en)
- Quantencomputer (CC-BY-SA-4.0, de)
- Flux Quantum Electronics (public-domain, en)
