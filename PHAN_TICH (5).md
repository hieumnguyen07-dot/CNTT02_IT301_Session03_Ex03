# Phân tích lỗi: trò chơi "Mã may mắn"

## 1. Chạy tay reverse_code("ABC")

| Lời gọi | Gọi tiếp | Giá trị trả về |
|---|---|---|
| reverse_code("ABC") | reverse_code("BC") | "A" + "CB" -> "ACB" (thực tế) |
| reverse_code("BC") | reverse_code("C") | "B" + "C" -> "BC" |
| reverse_code("C") | reverse_code("") | "C" + "" -> "C" |
| reverse_code("") | *(cơ sở đệ quy)* | "" |

**Cách sửa phần ghép:**
- Hiện tại reverse_code viết code[0] + reverse_code(code[1:]), giữ ký tự đầu ở phía trước nên không đảo được chuỗi.
- Sửa thành reverse_code(code[1:]) + code[0] (ghép ký tự đầu vào sau phần chuỗi còn lại đã đảo) hoặc code[-1] + reverse_code(code[:-1]).

## 2. Chạy tay is_symmetric("7887")

| Lời gọi | Chuỗi | Ghi chú |
|---|---|---|
| 1 | "7887" | Độ dài 4 (khác 1), code[0] == code[-1] == "7", gọi tiếp is_symmetric("88") |
| 2 | "88" | Độ dài 2 (khác 1), code[0] == code[-1] == "8", gọi tiếp is_symmetric("") |
| 3 | "" | Độ dài 0 (không khớp len(code) == 1), truy cập code[0] gây IndexError: string index out of range |

## 3. Vì sao "121" vẫn đúng; mã độ dài lẻ thử thêm

- Với "121" (độ dài lẻ 3), bước cắt code[1:-1] tạo ra "2" có độ dài 1, khớp điều kiện dừng if len(code) == 1: return True trước khi chạm tới chuỗi rỗng "".
- Các mã độ dài lẻ thử thêm: "12321", "A", "ABA", "12345".

## 4. Cơ sở mới; kiểm tra với "", "11", "12"

- **Cơ sở mới:** Nếu chuỗi rỗng (len(code) == 0 hoặc code == "") hoặc độ dài 1 (len(code) == 1), trả về True (ví dụ: if len(code) <= 1: return True).
- **Kiểm tra với "":** Gặp điều kiện cơ sở len(code) == 0 -> trả về True.
- **Kiểm tra với "11":** len == 2, "1" == "1", gọi is_symmetric("") -> gặp cơ sở độ dài 0 -> trả về True.
- **Kiểm tra với "12":** len == 2, "1" != "2" -> trả về False.

## 5. Ba câu hỏi kiểm tra sau khi sửa

1. reverse_code có trả về đúng chuỗi đảo ngược cho chuỗi rỗng "", chuỗi 1 ký tự, chuỗi chẵn/lẻ và vẫn tuân thủ cách viết đệ quy (không dùng vòng lặp hay lát cắt đảo [::-1]/reversed) không?
2. is_symmetric có trả về đúng kết quả cho chuỗi rỗng "", chuỗi 1 ký tự, chuỗi đối xứng chẵn/lẻ và chuỗi không đối xứng chẵn/lẻ không?
3. Khi chạy python kiem_tra.py, tất cả các bài kiểm tra có vượt qua mà không phát sinh IndexError hay RecursionError không?

## 6. Số lời gọi với mã dài k ký tự; mã 5.000 ký tự

- **Với mã dài $k$ ký tự:**
  - reverse_code gọi đệ quy lùi từng ký tự cho tới chuỗi rỗng "", tạo ra $k + 1$ lời gọi hàm.
  - is_symmetric thu hẹp 2 ký tự mỗi bước nên thực hiện tối đa khoảng $\lfloor k / 2 \rfloor + 1$ lời gọi (nếu không dừng sớm do khác ký tự).
- **Với mã dài 5.000 ký tự:**
  - reverse_code thực hiện 5.001 lời gọi hàm.
  - is_symmetric thực hiện tối đa 2.501 lời gọi hàm.
  - Cả hai đều có độ sâu đệ quy vượt ngưỡng giới hạn mặc định 1.000 của Python nếu chạy trực tiếp mà không tăng giới hạn đệ quy (sys.setrecursionlimit).
