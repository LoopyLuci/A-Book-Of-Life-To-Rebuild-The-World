# Giảm thiểu sai số lượng tử

> **Domain:** quantum | **Difficulty:** master | **Safety:** green

*Chỉ là tài liệu tham khảo. Hãy kiểm chứng thông tin này với nguồn gốc và chuyên gia có chứng chỉ trước khi hành động. Mục này không phải là nguồn thông tin duy nhất.*

## Overview

Giảm thiểu sai số làm giảm tác động của nhiễu lên kết quả của một mạch lượng tử có nhiễu. Nó chạy một tập hợp mạch và áp dụng xử lý hậu kỳ lên dữ liệu đo được. Nó không sửa sai số trong khi chạy như sửa sai số lượng tử, nên chỉ có thể dùng kết quả của các mạch có nhiễu. Người đọc sẽ có thể nêu tên các phương pháp giảm thiểu chính, nói phương pháp nào giả định điều gì, và nói mỗi phương pháp tốn thêm bao nhiêu phép đo.

## Prerequisites

- Mục về sửa sai số lượng tử, hoặc hiểu biết thực tế về nó.
- Hiểu biết thực tế về giá trị kỳ vọng và về thuật toán biến phân, như bộ giải trị riêng lượng tử biến phân.
- Được đào tạo về điện toán lượng tử và thống kê cho dữ liệu lấy mẫu. Mục này không cung cấp phần đào tạo đó.

## Materials & Tools

Không có. Mục này mô tả các phương pháp và không đưa ra bước phần mềm, phần cứng hay vận hành nào. Các thành phần mà phương pháp sử dụng là:

- Một bộ xử lý lượng tử có nhiễu, loại mà bài viết về NISQ gọi là thiết bị NISQ.
- Một bộ xử lý cổ điển, dùng cho xử lý hậu kỳ và cho bộ tối ưu hóa.
- Một tập hợp mạch, được chạy thay cho một mạch đơn.

## Procedure

1. Chọn một mạch có đầu ra là giá trị kỳ vọng. Trong một thuật toán biến phân, bộ xử lý lượng tử tính giá trị kỳ vọng của hệ đối với một đại lượng quan sát được, thường là Hamiltonian, và bộ tối ưu hóa cổ điển cải thiện ước lượng.
2. Chạy một tập hợp mạch, không phải một mạch. Các phương pháp giảm tác động của nhiễu bằng cách chạy tập hợp đó và xử lý hậu kỳ dữ liệu đo được.
3. Chọn một phương pháp. Bài viết về NISQ nêu ba phương pháp: ngoại suy về nhiễu bằng không, kiểm chứng đối xứng và khử sai số theo xác suất.
4. Với ngoại suy về nhiễu bằng không, cố ý khuếch đại nhiễu của mạch rồi ngoại suy kết quả về giới hạn nhiễu bằng không. Phương pháp giả định sai số tăng theo cách có thể dự đoán được khi mức nhiễu tăng. Khớp một hàm đa thức hoặc hàm mũ vào dữ liệu có nhiễu để suy ra kết quả không có nhiễu.
5. Với kiểm chứng đối xứng, so sánh mỗi kết quả đo được với một định luật bảo toàn của hệ, chẳng hạn số hạt hoặc spin trong một bài toán hóa học. Loại bỏ kết quả vi phạm đối xứng, hoặc hiệu chỉnh nó bằng lựa chọn hậu kỳ (post-selection).
6. Với khử sai số theo xác suất, viết các phép toán lý tưởng thành tổ hợp tuyến tính của các phép toán có nhiễu có thể chạy trên phần cứng. Chi phí lấy mẫu thường tăng theo hàm mũ với tỷ lệ sai số.
7. Lập kế hoạch chi phí. Giảm thiểu cần nhiều phép đo hơn mạch không được giảm thiểu. Một biến thể của ngoại suy về nhiễu bằng không có hỗ trợ độ tinh khiết đạt được mức sai số cao hơn, nơi ngoại suy thông thường thất bại, nhưng phải trả bằng các phép đo bổ sung.

Các nguồn đã đọc cho mục này không đưa ra con số chi phí của phương pháp nào, nên ở đây cũng không đưa ra con số nào. Người đọc nên lấy con số đó từ nguồn gốc.

## Safety Notes

- Không có nguy cơ vật lý nào được mô tả trong mục này. Nguy cơ là kết quả sai. Một giá trị đã giảm thiểu có thể trông chính xác hơn thực tế, và mỗi phương pháp chỉ đúng trong phạm vi giả định của nó.
- Khử sai số theo xác suất chỉ phù hợp với các mạch có nhiễu tương đối thấp, vì chi phí lấy mẫu của nó tăng theo hàm mũ với tỷ lệ sai số.
- Việc chọn phương pháp nên phù hợp với bài toán và phần cứng. Kiểm tra kết quả với nguồn gốc trước khi dựa vào nó.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Noisy intermediate-scale quantum computing (CC-BY-SA-4.0, en)
- Quantum error correction (CC-BY-SA-4.0, en)
- Quantenfehlerkorrektur (CC-BY-SA-4.0, de)
- Variational quantum eigensolver (CC-BY-SA-4.0, en)
