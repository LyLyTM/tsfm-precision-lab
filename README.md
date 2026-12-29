# tsfm-precision-lab

Kiểm chứng số học chính xác (Fraction) các con số trong abstract về
**độ chính xác tương đối hạn chế của foundation model chuỗi thời gian**
(arXiv:2612.44540, Yusuf Talha Başak, Yusuf Faruk Güldemir, Yousef
Alkhanafseh, Ahmad Burak Ercan, nộp 28/12/2026). Chỉ đọc abstract (bản
tái đăng kèm mã arXiv); repo này **không** tái lập 18 foundation model,
transformer tự huấn luyện hay phương pháp Burg. Mọi mô hình đồ chơi đều
ghi rõ là đồ chơi.

## Bối cảnh từ abstract

- Trên chuỗi tự hồi quy gần xác định mô phỏng, sai số tránh được lớn hơn
  chính nhiễu ở **50-95%** dự báo của **18 foundation model** công khai
  và **24%** dự báo của transformer tác giả tự huấn luyện; phương pháp
  cổ điển của Burg "hầu như không bao giờ" thất bại (không con số).
- Nguyên nhân được nêu: sai số của mạng phụ thuộc công suất đầu vào và
  giảm quá chậm khi nhiễu giảm — thiếu độ chính xác tương đối.
- Can thiệp không huấn luyện: khớp bộ lọc tuyến tính ngắn vào ngữ cảnh,
  mạng dự báo phần dư, nghịch đảo bộ lọc. Thất bại còn **1-27%** (model
  công khai) và **0,1%** (transformer tự huấn luyện).
- Độ chính xác đo một lần trên chuỗi mô phỏng dự đoán trước tín hiệu ghi
  thật nào được bộ lọc cải thiện ở bước đầu: đúng **48/49** ca dự đoán
  (mạch, hô hấp, thủy triều, chuyển động đất, hỗn loạn mô phỏng).
- Chỉ dùng bộ lọc nơi độ chính xác không đủ: loại trừ được tăng sai số
  **5%** ở **89/90** ca dữ liệu mới mà bộ lọc được dùng. Giá an toàn:
  Toto 2.0 thất bại **14%** thay vì **1%** trên chuỗi gần xác định.
- Cải thiện chỉ ở vài bước đầu; với quá trình tự hồi quy, Burg vẫn tốt hơn.

Abstract không nêu: số dự báo sau mỗi tỉ lệ phần trăm, ghép cặp
trước/sau theo từng model, độ lớn sai số (chỉ ngưỡng nhị phân "lớn hơn
nhiễu"), tỉ lệ thất bại của Burg, số ca bộ lọc bị bỏ qua trong chế độ
chọn lọc, hay phân bổ 49 ca theo 5 loại tín hiệu.

## Phát hiện

- **Trung bình chắc chắn cải thiện dù không biết phân phối:** chỉ biết
  min/max qua 18 model, trung bình trước lọc nằm trong
  **[52,5%; 92,5%]**, sau lọc trong **[2,44%; 25,56%]**. Hai khoảng
  không chạm nhau — ngay cả kịch bản xấu nhất sau lọc (17 model ở 27%)
  vẫn dưới kịch bản tốt nhất trước lọc (17 model ở 50%). Nhưng khoảng
  trung bình rộng 40 điểm trước lọc: "50-95%" tương thích cả với đa số
  model ở đầu tốt lẫn đa số ở đầu xấu.
- **Đầu mút không ghép cặp vẫn cho sàn cắt:** model còn 27% sau lọc từng
  ở ≥50% nên đã cắt ≥**46%** tương đối; model đạt 1% cắt ≥**98%**; model
  95% trước lọc xuống ≤27% cắt ≥**68/95 ≈ 71,6%**. Ngược lại, mức cắt
  của từng model cụ thể không suy ra được — model 50% có thể chỉ xuống
  27% trong khi model 95% xuống 1%.
- **Transformer tự huấn luyện thắng mọi model công khai ở cả hai đầu:**
  24% trước lọc đã thấp hơn model công khai tốt nhất 26 điểm; sau lọc
  0,1% là giảm đúng **240x** (cắt 239/240 ≈ 99,58%), trong khi model
  công khai tốt nhất sau lọc (1%) vẫn gấp **10x**, tệ nhất (27%) gấp
  **270x**. Tính cả làm tròn (24% tới nguyên, 0,1% tới 0,1), tỉ lệ 240x
  thật ra nằm trong **[156,7x; 490x)** — con số đẹp nhất của abstract
  cũng là con số nhạy làm tròn nhất.
- **48/49 và 89/90 là đếm nhỏ:** 48/49 ≈ 97,96% nhưng Wilson 95% chỉ
  **[89,3%; 99,6%]**; đồ chơi nhị thức: độ chính xác dự đoán thật 90%
  vẫn cho ≥48/49 với xác suất ~3,7%, thật 95% cho ~29,0%. 89/90 ≈
  98,89%, Wilson **[94,0%; 99,8%]**; tỉ lệ an toàn thật 95% cho ≥89/90
  với ~5,7%. Cả hai đều là bằng chứng mạnh nhưng chưa phải "gần như
  luôn đúng" ở mức 99%.
- **89/90 là tỉ lệ có điều kiện:** mẫu số là ca bộ lọc *được dùng* trong
  chế độ chọn lọc, không phải mọi ca; số ca bị bỏ qua không nêu. Và
  "không loại trừ được tăng 5%" ở 1 ca còn lại không đồng nghĩa sai số
  thật sự tăng >5% — đó là giới hạn sức mạnh kiểm định, không phải một
  thất bại đã đo.
- **Giá chọn lọc của Toto 2.0 đo được, lợi ích thì không cùng đơn vị:**
  1% → 14% là **14x** thất bại, +13 điểm, tức **+130 thất bại/1.000**
  chuỗi gần xác định. Đổi lại là tránh rủi ro tăng sai số trên tín hiệu
  ghi thật — hai quần thể khác nhau, abstract không cho tỉ giá chung
  nên không kết luận được chọn lọc "đáng" hay không từ các số này.
- **Ngưỡng nhị phân giấu độ lớn:** "thất bại" = sai số tránh được > nhiễu.
  Model thất bại 95% có thể chỉ vượt nhiễu 1% mỗi lần, model thất bại
  50% có thể vượt 100x ở nửa còn lại — thứ hạng theo tỉ lệ thất bại
  không phải thứ hạng theo sai số. Tương tự "Burg hầu như không bao giờ"
  không có mẫu số nên không đặt được cạnh 0,1%.
- **49 ca trên 5 loại tín hiệu** trung bình 9,8 ca/loại; ca dự đoán sai
  duy nhất có thể là toàn bộ một loại tín hiệu nếu loại đó chỉ có 1 ca —
  phân bổ không nêu nên không khẳng định được tính đều khắp loại.

## Chạy

```bash
python3 -m unittest discover -s tests -v
python3 benchmarks/run_benchmarks.py
```

Thư viện chuẩn thuần, không phụ thuộc ngoài.

## English summary

Exact-arithmetic (Fraction) audit of the abstract numbers in
arXiv:2612.44540 on limited relative precision in time-series foundation
models. Mean failure over the 18 public models is provably in
[52.5%, 92.5%] before the linear-filter fix and [2.44%, 25.56%] after,
so the average improvement holds for every distribution consistent with
the reported ranges; unpaired endpoints still floor each model's relative
cut (≥46% for the worst post-filter model). The authors' own transformers
improve 24% → 0.1% (240x, but rounding alone allows [156.7x, 490x)).
The 48/49 and 89/90 counts carry Wilson intervals [89.3%, 99.6%] and
[94.0%, 99.8%]; the 89/90 is conditional on filter use. Selective
filtering costs Toto 2.0 a 14x failure increase (+130/1000) on
near-deterministic series, a different population from the recorded
signals it protects, so no common exchange rate exists in the abstract.
