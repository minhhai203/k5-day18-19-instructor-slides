# K5 Track 1 Day 18–19: Lab Deck (React)

Deck Lab Coach cho bài lab gộp **Day 18 (Human-Centered AI Design) + Day 19 (Prototype Interview)**, Track 1 — AI Business & Product. Cùng khung với deck Day 13/14 ([minhhai203/k5-day14-instructor-slides](https://github.com/minhhai203/k5-day14-instructor-slides)): Vite + React, timer theo chặng, ghi chú giảng viên, nút Chi tiết.

## Live

https://minhhai203.github.io/k5-day18-19-instructor-slides/

Link deck là công khai.

**Chỉ có lớp sáng: 09:00 đến 13:00.** Không có lớp chiều, không có nút đổi ca. Hạn nộp: 23:59 ngày 3/12 (GMT+7).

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

Rail theo 6 chặng của đề; Chặng 6 tách hai node vì có hai timer: 6a thử A/B/C (60 phút), 6b tổng hợp Next Change (20 phút). Timer tự chạy khi mở slide chặng: 15 · 20 · 30 · 80 · 15 · 60 · 20 phút.

## Phím tắt

| Phím | Việc |
|------|------|
| ← → / Space | Đổi slide |
| D | Chi tiết |
| P / R | Dừng hoặc chạy timer / đặt lại |
| M / B | Âm báo / nhạc nền |
| N | Ghi chú giảng viên |
| F | Toàn màn hình |
