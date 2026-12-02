# K5 Track 1 Day 18–19: Lab Deck (React)

Deck Lab Coach cho bài lab gộp **Day 18 (Human-Centered AI Design) + Day 19 (Prototype Interview)**, Track 1 — AI Business & Product. Cùng khung với deck Day 13/14 ([minhhai203/k5-day14-instructor-slides](https://github.com/minhhai203/k5-day14-instructor-slides)): Vite + React, timer theo chặng, ghi chú giảng viên, nút Chi tiết.

## Live

https://minhhai203.github.io/k5-day18-19-instructor-slides/

Link deck là công khai.

**Hai buổi lab: 11:00–13:00 ngày 18 và 11:00–13:00 ngày 19** (2 × 120 = 240 phút như đề). Không có ca chiều, không có nút đổi ca. Hạn nộp: 23:59 ngày 3/12 (GMT+7).

Nguồn: bản xuất khoá `ai20k-cohort-5-l34-t1` ngày 2026-12-02 — ebook lab ngày 19 (Đề bài, Chặng 1–6, Quy tắc dùng AI, Nộp bài), slide ngày 18 (Design the Experiment, Human-centered AI Design) và slide Prototype Interview. Runbook học viên: AICodelabs `content/codelabs/day18-19-track1-prototype-interview.md`.

## Sửa nội dung

```bash
python3 -I content/build_content.py
```

## Dev và build

```bash
cd app
npm install
npm run dev
npm run build   # output: app/dist, base path /k5-day18-19-instructor-slides/
# deploy: copy app/dist/ vào minhhai203.github.io/k5-day18-19-instructor-slides/ rồi push
```

## Rail và timer

Rail theo 6 chặng của đề, 8 node: Chặng 4 cắt qua hai ngày (4a: 55 phút cuối ngày 18, 4b: 25 phút đầu ngày 19), Chặng 6 có hai timer (6a thử 60 phút, 6b tổng hợp 20 phút). Ngày 18: 1 · 2 · 3 · 4a (15 · 20 · 30 · 55). Ngày 19: 4b · 5 · 6a · 6b (25 · 15 · 60 · 20). Slide "Hết ngày 18 → ngày 19" nằm giữa hai buổi.

## Phím tắt

| Phím | Việc |
|------|------|
| ← → / Space | Đổi slide |
| D | Chi tiết |
| P / R | Dừng hoặc chạy timer / đặt lại |
| M / B | Âm báo / nhạc nền |
| N | Ghi chú giảng viên |
| F | Toàn màn hình |
