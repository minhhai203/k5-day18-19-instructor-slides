"""Builds app/src/slides/content.json for the K5 Track 1 Day 18–19 lab deck.

Same frame as the Day 13/14 decks (minhhai203/k5-day14-instructor-slides): short main view
(title + workflow + key template + common mistakes), full text behind "Chi tiết", speaker notes.

Day 18 has no lab of its own: the Day 18 lab is merged into Day 19. One team lab, one group repo,
submitted once at "Lab Submission" of Day 19, deadline 23:59 on 3/12.

Facts come from the course export ai20k-cohort-5-l34-t1 (2026-12-02):
- Day 19 lab ebooks (Đề bài, Dữ liệu đầu vào, Chặng 1–6, Quy tắc dùng AI, Nộp bài và tiêu chí).
- Day 18 slides "Design the Experiment", "Human-centered AI Design"; Day 19 slide "Prototype Interview".
Runbook for students: AICodelabs content/codelabs/day18-19-track1-prototype-interview.md.

Two lab sessions, 11:00 to 13:00 on Day 18 and on Day 19 (2 × 120 = 240 minutes, the brief's six stages).
Stages 1–3 and the first 55 minutes of stage 4 run on Day 18; the rest of stage 4, stage 5 and stage 6 on Day 19.

Run from the repo root:  python3 -I content/build_content.py
"""
import json
import pathlib

ICONS = json.loads((pathlib.Path(__file__).resolve().parent / "icons.json").read_text())

S = []


def slide(title, html, notes, cp=None, minutes=None, label=None, done=None):
    """Main view = SHORT[index]. The full text of each call goes behind "Chi tiết"."""
    i = len(S)
    full = html.strip().replace("{ICONS_ANTI}", ICONS["anti"])
    short = SHORT.get(i)
    S.append({
        "index": i,
        "title": title,
        "html": short.strip() if short else full,
        "detail": full if short and short.strip() != full else None,
        "notes": notes.strip(),
        "activeCp": cp,
        "timerMin": minutes,
        "timerLabel": label,
        "completedThrough": done,
    })


def meta(**rows):
    names = {"when": "Giờ", "who": "Ai làm", "write": "Ghi vào", "out": "Sản phẩm"}
    body = "".join(f"<div><dt>{names[k]}</dt><dd>{v}</dd></div>" for k, v in rows.items())
    return f'<dl class="meta">{body}</dl>'


def coach(*items):
    li = "".join(f"<li>{x}</li>" for x in items)
    return f'<section class="coach"><h3>{ICONS["coach"]}Cách làm</h3><ul>{li}</ul></section>'


def anti(*items, title="Lỗi thường gặp"):
    li = "".join(f"<li>{x}</li>" for x in items)
    return f'<section class="anti"><h3>{ICONS["anti"]}{title}</h3><ul>{li}</ul></section>'


def check(text, title="Tự kiểm tra"):
    return f'<section class="selfcheck"><h3>{ICONS["check"]}{title}</h3><p>{text}</p></section>'


def notes(title, *items):
    li = "".join(f"<li>{x}</li>" for x in items)
    return f"<strong>{title}</strong>\n<ul>{li}</ul>"


def flow(*steps, cls=""):
    """steps: (label, sub) or (label, sub, "key") to highlight one step."""
    li = []
    for s in steps:
        label, sub = s[0], s[1]
        key = ' class="is-key"' if len(s) > 2 else ""
        sub_html = f"<span>{sub}</span>" if sub else ""
        li.append(f"<li{key}><b>{label}</b>{sub_html}</li>")
    return f'<ol class="flow {cls}">{"".join(li)}</ol>'


def goal(text, label="Qua cổng khi"):
    return f'<p class="goal"><span class="goal-label">{label}</span><span class="goal-text">{text}</span></p>'


def mid(tpl=None, pitfalls=()):
    """Middle row: the key template next to the two or three most common mistakes."""
    parts = []
    if tpl:
        parts.append(f'<pre class="code code--wrap">{tpl.strip()}</pre>')
    if pitfalls:
        li = "".join(f"<li>{x}</li>" for x in pitfalls)
        parts.append(f'<section class="anti"><h3>{ICONS["anti"]}Lỗi hay gặp</h3><ul>{li}</ul></section>')
    return f'<div class="mid">{"".join(parts)}</div>' if parts else ""


def short_cp(title, when, steps, done_when, tpl=None, pitfalls=(), label="Qua cổng khi"):
    return f"""
<h2 class="title">{title}</h2>
<p class="when">{when}</p>
{flow(*steps)}
{mid(tpl, pitfalls)}
{goal(done_when, label)}
"""


# Writing rules (same as Day 13/14): one sentence = one idea, instructions start with the verb,
# talk to the student. File names and the repo name stay exactly as in the brief.

_TL18 = [
    ("11:00", "1", "Giả thuyết", 15, ""),
    ("11:15", "2", "3 Options", 20, ""),
    ("11:35", "3", "Design pass", 30, ""),
    ("12:05", "4a", "Dựng prototype", 55, "is-key"),
]
_TL19 = [
    ("11:00", "4b", "Hoàn thiện, thử chéo", 25, ""),
    ("11:25", "5", "Kịch bản", 15, ""),
    ("11:40", "6a", "Thử A/B/C", 60, "is-key"),
    ("12:40", "6b", "Next Change", 20, ""),
]
assert sum(t[3] for t in _TL18) == 120 and sum(t[3] for t in _TL19) == 120


def _timeline(rows):
    return "".join(
        f'<li class="{c}" style="--m:{m}"><span class="tl-time">{t}</span><b>Chặng {cp}</b><span class="tl-name">{n}</span></li>'
        for t, cp, n, m, c in rows
    )


SHORT = {
    0: """
<div class="title-slide">
  <div class="title-copy">
    <p class="course"><b>Day 18–19</b> · AI20k K5 · Track 1 · {{SESSION}}, {{SESSION_RANGE}}</p>
    <h1 class="hero">Ba prototype. Ba người thử. Một Next Change.</h1>
    <p class="lede">Từ Hypothesis Problem ngày 17 → ba cách chia việc Người – AI → mang cả A/B/C đi thử với người thật → chốt một thay đổi cho vòng sau.</p>
  </div>
  <figure class="title-proof">
    <figcaption>Cuối buổi, repo nhóm có:</figcaption>
<pre class="code code--big"><span class="c"># K5-Track1-Day19-TenNhom</span>
3 micro-prototype  A · B · C
3 Feedback Notes   mỗi người 1
1 Next Change      cả nhóm</pre>
  </figure>
</div>
<div class="facts">
  <section><h2>Hình thức</h2><p>Nhóm 3 người · 2 buổi × 120 phút</p></section>
  <section><h2>Nộp</h2><p>1 repo nhóm · mỗi người dán link</p></section>
  <section><h2>Hạn nộp</h2><p>{{DEADLINE}}</p></section>
  <section><h2>Phím</h2><p><kbd>←</kbd> <kbd>→</kbd> đổi slide · <kbd>D</kbd> chi tiết</p></section>
</div>
""",
    1: f"""
<h2 class="title">Một bài lab cho hai ngày</h2>
{flow(
    ("Ngày 17", "Problem evidence"),
    ("Ngày 18", "Lý thuyết: experiment, Human–AI"),
    ("Ngày 19", "Solution experiment", "key"),
    ("Nộp 1 lần", "Lab Submission ngày 19"),
)}
<div class="grid grid-2">
  <section class="panel">
    <h3>Mang theo từ ngày 17</h3>
    <ul class="plain">
      <li>Insight Summary · Hypothesis Problem</li>
      <li>3 Practice Notes · Solution Parking Lot (≥ 5 ý)</li>
      <li>Conversation Guide</li>
    </ul>
  </section>
  <section class="panel panel--do">
    <h3>Hôm nay</h3>
    <p>Không tìm vấn đề mới. Giữ đúng case ngày 17, mở rộng sang <b>giải pháp</b>.</p>
    <p class="cp-ref">Evidence về problem chưa phải evidence về solution.</p>
  </section>
</div>
""",
    2: f"""
<h2 class="title">Lịch lab: 2 buổi, 11:00–13:00</h2>
<h3 class="sub">Ngày 18 · thiết kế và bắt đầu dựng</h3>
<ol class="timeline">{_timeline(_TL18)}</ol>
<h3 class="sub">Ngày 19 · hoàn thiện, thử với người thật, chốt</h3>
<ol class="timeline">{_timeline(_TL19)}</ol>
<div class="grid grid-2">
  {goal("Hết ngày 18: có Hypothesis, A/B/C, Decision Table và 3 prototype đang dựng trên chung context.", "13:00 ngày 18")}
  {goal("11:40 ngày 19 tester phải có mặt. Hẹn lại người đã phỏng vấn ở ngày 17 ngay từ ngày 18.", "Mốc cứng")}
</div>
"""
,
    3: """
<h2 class="title">Chia vai trong nhóm</h2>
<table class="data">
  <thead><tr><th></th><th>Chặng 1–3</th><th>Chặng 4 · dựng</th><th>Chặng 6 · dẫn phiên thử</th></tr></thead>
  <tbody>
    <tr><td><b>Thành viên 1</b></td><td rowspan="3">Cả nhóm cùng làm</td><td>Option A</td><td>Tester 1 thử <b>cả A, B, C</b></td></tr>
    <tr><td><b>Thành viên 2</b></td><td>Option B</td><td>Tester 2 thử <b>cả A, B, C</b></td></tr>
    <tr><td><b>Thành viên 3</b></td><td>Option C</td><td>Tester 3 thử <b>cả A, B, C</b></td></tr>
  </tbody>
</table>
<p class="note">Tester của mỗi người = chính người bạn đã phỏng vấn ở ngày 17. Không chỉ mang option mình dựng đi thử.</p>
""",
    4: """
<h2 class="title">Bảy luật thép</h2>
<ol class="cards cards--3">
  <li><b>1 · Một bài toán</b><span>A/B/C cùng user, cùng tình huống, cùng vấn đề.</span></li>
  <li><b>2 · Ba cơ chế</b><span>Không phải ba giao diện khác màu, khác chữ.</span></li>
  <li><b>3 · Rõ Người – AI</b><span>Ai làm bước nào, ai quyết ở khoảnh khắc then chốt.</span></li>
  <li><b>4 · Vừa đủ để thử</b><span>2–3 màn hình. Không login, không API thật.</span></li>
  <li><b>5 · Thử cả A/B/C</b><span>Mỗi tester so sánh đủ ba option, thứ tự luân phiên.</span></li>
  <li><b>6 · Hành vi trước</b><span>Ghi điều họ làm, rồi mới diễn giải.</span></li>
</ol>
<p class="note"><b>7 · Không tuyên bố validated.</b> Ba phiên thử chỉ tìm lỗi tương tác và hướng cho vòng sau.</p>
""",
    5: f"""
<h2 class="title">Repo nhóm: tên và 7 file</h2>
<pre class="code code--wrap">K5-Track1-Day19-<b>TenNhom</b>
<span class="c"># nhóm "Sao Mai" → K5-Track1-Day19-SaoMai</span></pre>
<div class="grid grid-2">
  <section class="panel">
    <h3>Đặt tên thế nào</h3>
    <ul class="plain">
      <li><code>K5-Track1-Day19-</code>: giữ nguyên, kể cả khi bài gộp Day 18–19.</li>
      <li><code>TenNhom</code>: tên nhóm ghi ở dòng <b>Tên nhóm</b> đầu bài lab (dùng tiếp tên nhóm ngày 17).</li>
      <li>Không dấu, không khoảng trắng, viết hoa chữ đầu mỗi từ.</li>
      <li>Cả nhóm một repo; ba người nộp cùng một link.</li>
    </ul>
  </section>
  <section class="panel">
    <h3>7 file bắt buộc</h3>
    <ul class="plain">
      <li><code>TEAM.md</code> · <code>README.md</code> (6 mục)</li>
      <li><code>three-option-design-sheet.md</code> · <code>prototype-link.md</code></li>
      <li><code>prototype-feedback-MaHocVien.md</code> × 3</li>
      <li><code>group-feedback-synthesis.md</code> · <code>ai-support-log.md</code></li>
    </ul>
  </section>
</div>
"""
,
    6: short_cp(
        "Chặng 1 · Khoá giả thuyết",
        "11:00–11:15 ngày 18 · cả nhóm · ghi vào <code>three-option-design-sheet.md</code>",
        [("Đọc to Insight Summary", "5 phút"), ("Chọn insight làm điểm tựa", None), ("Viết câu 5 thành tố", "10 phút", "key"), ("Ghi bằng chứng + ẩn số", None)],
        "Đủ 5 thành tố · ≥ 1 bằng chứng trích Insight Summary ngày 17 · 1 ẩn số buổi thử phải trả lời",
        tpl="""Khi [Situation], [User] gặp khó khi [Job]
bởi vì [Barrier], dẫn đến [Consequence].
- Bằng chứng ngày 17: ...
- Ẩn số cần thử hôm nay: ...""",
        pitfalls=("Đổi case vì case khác dễ làm prototype hơn.", "Coi Insight Summary là bằng chứng giải pháp đã đúng."),
    ),
    7: short_cp(
        "Chặng 2 · Ba Solution Options",
        "11:15–11:35 ngày 18 · cả nhóm · mở lại Solution Parking Lot",
        [("Chọn 3 hướng", "Từ Parking Lot"), ("Đặt lên phổ tự trị", "Thấp · vừa · cao"), ("Comparison Contract", "70% giữ · 30% khác", "key"), ("Distance Check", "3 câu, không nói về UI")],
        "A/B/C cùng user, task, đích đến · khác rõ cơ chế hoặc cách chia quyền Người – AI",
        tpl="""GIỮ NGUYÊN  user · situation · task · outcome · data fixture
KHÁC NHAU   mechanism · user action · AI action
            trigger · trade-off
A khác B ở chỗ: ...   (không nhắc màu, bố cục, chữ)""",
        pitfalls=("Ba option chỉ khác màu, vị trí nút, câu chữ.", "Dựng một option thật tệ để hai cái kia thắng."),
    ),
    8: """
<h2 class="title">Ví dụ: AI Tutor, cùng một khoảnh khắc</h2>
<p class="lede">Learner vừa trả lời sai lần thứ hai. Giữ nguyên learner, nội dung, mục tiêu tiếp tục học.</p>
<table class="data">
  <thead><tr><th></th><th>A · User-led</th><th>B · Collaborative</th><th>C · Proactive</th></tr></thead>
  <tbody>
    <tr><td><b>Trigger</b></td><td>Learner tự mở Help</td><td>AI hỏi khi thấy dấu hiệu</td><td>AI tự phát hiện, tự mở</td></tr>
    <tr><td><b>User quyết</b></td><td>Chọn loại trợ giúp</td><td>Xác nhận hoặc sửa chẩn đoán</td><td>Duyệt, bỏ qua hoặc sửa</td></tr>
    <tr><td><b>Đánh đổi</b></td><td>Phải tự biết mình cần gì</td><td>Thêm một bước hỏi–đáp</td><td>Dễ gián đoạn, dễ bị nghi</td></tr>
  </tbody>
</table>
<p class="note">Bỏ hết phần hình đi — còn mô tả được ba cơ chế khác nhau không? Đây là ví dụ để đối chiếu, không phải đáp án cho case của nhóm.</p>
""",
    9: short_cp(
        "Chặng 3 · Human–AI Design pass",
        "11:35–12:05 ngày 18 · cả nhóm · chỉ cho điểm tương tác then chốt",
        [("Expectation", "AI làm được, không làm được gì"), ("Role &amp; Agency", "Act · Ask · Don't Act", "key"), ("Evidence", "Dựa vào đâu, chắc tới đâu"), ("Control &amp; Recovery", "Edit · Undo · Stop · thoát")],
        "Cả 3 option rõ người làm gì, AI làm gì · mức tự chủ cân với chi phí khi sai · luôn có đường sửa hoặc quay lại",
        tpl="""Act        chắc chắn cao, sai ít hậu quả
Ask        tác động đáng kể → hỏi trước
Don't Act  tiền · pháp lý · sức khoẻ · cảm xúc""",
        pitfalls=("AI tự gửi, tự chuyển tiền mà không có nút dừng hay hoàn tác.", "Vẽ cả ứng dụng thay vì một khoảnh khắc."),
    ),
    10: short_cp(
        "Chặng 4a · Dựng 3 micro-prototype",
        "12:05–13:00 ngày 18 · 55 phút · mỗi người một option",
        [("0–10'", "Cả nhóm: chung context + data fixture + task"), ("10–55'", "TV1 dựng A · TV2 B · TV3 C", "key"), ("13:00", "Lưu link vào prototype-link.md")],
        "Ba option chạy được từ cùng màn bối cảnh, cùng dữ liệu mẫu; link đã lưu trong repo",
        tpl="""Màn 1 · Common Context
       giống hệt ở A/B/C
Màn 2 · Critical Interaction
       điểm khác duy nhất
Màn 3 · Result / Decision
       Duyệt · Sửa · Hoàn tác
Được: Figma · HTML · giấy · canned output · Wizard of Oz""",
        pitfalls=("Nối API thật, làm đăng nhập, làm full app.", "Lorem ipsum thay vì dữ liệu mẫu thật.", "Mỗi người tự làm context riêng."),
        label="Hết ngày 18",
    ),
    11: f"""
<h2 class="title">Hết ngày 18 → bắt đầu ngày 19</h2>
<div class="grid grid-2">
  <section class="panel">
    <h3>13:00 ngày 18, repo nhóm đã có</h3>
    <ul class="checklist">
      <li>Hypothesis Problem 5 thành tố (Gate 1)</li>
      <li>Option A/B/C, Contract, Distance Check (Gate 2)</li>
      <li>Human–AI Decision Table (Gate 3)</li>
      <li>3 prototype đang dựng, link trong <code>prototype-link.md</code></li>
      <li>Tester ngày 17 đã hẹn <b>11:40 ngày 19</b></li>
    </ul>
  </section>
  <section class="panel panel--do">
    <h3>Ngày 19, 11:00–13:00</h3>
    {flow(("11:00", "Hoàn thiện, thử chéo"), ("11:25", "Kịch bản"), ("11:40", "Thử A/B/C", "key"), ("12:40", "Next Change"))}
    <p class="cp-ref">Nộp link repo trước {{{{DEADLINE}}}}.</p>
  </section>
</div>
"""
,
    12: short_cp(
        "Chặng 4b · Hoàn thiện và thử chéo",
        "11:00–11:25 ngày 19 · 25 phút · phút 55–80 của Chặng 4",
        [("55–65'", "Thêm Edit, Undo, evidence, cảnh báo"), ("65–75'", "Đổi máy bấm thử chéo", "key"), ("75–80'", "Thứ tự A/B/C, link công khai, Reset")],
        "Người ngoài nhóm tự mở link, tự làm cùng task qua A, B, C và quay về điểm đầu, không ai giải thích",
        tpl="""Thử chéo
TV1 bấm B, C · TV2 bấm A, C · TV3 bấm A, B
Test-ready = tự vận hành · chung điểm xuất phát
  dữ liệu thật · thấy nút sửa · có Reset""",
        pitfalls=("Không có đường sửa hay quay lại khi AI sai.", "Một option đẹp vượt trội lấn át hai cái kia.", "Link Figma chưa mở quyền xem."),
        label="Gate 4",
    ),
    13: short_cp(
        "Chặng 5 · Chuẩn bị kịch bản thử",
        "11:25–11:40 ngày 19 · mỗi người viết vào đầu file feedback của mình",
        [("Context Question", "≤ 2 phút, 1 câu"), ("Outcome Task", "Chỉ đích, không chỉ đường", "key"), ("Thứ tự A/B/C", "Luân phiên giữa 3 phiên"), ("7 hành vi cần quan sát", None)],
        "Mỗi người có câu mở đầu, một task chung cho cả A/B/C và bảng 7 hành vi để ghi",
        tpl="""✕ "Bấm Help → chọn Hint → xem AI giải thích."
✓ "Tìm sự trợ giúp phù hợp và quay lại tiếp tục bài."
Quan sát: first action · do dự · đọc/bỏ evidence
  hiểu sai · hỏi trợ giúp · sửa/phục hồi · chọn + đánh đổi""",
        pitfalls=("Task kiểu cầm tay chỉ việc.", "Đổi task giữa các option."),
        label="Sẵn sàng khi",
    ),
    14: short_cp(
        "Chặng 6a · Thử A/B/C với 3 người",
        "11:40–12:40 ngày 19 · 3 phiên × 20 phút · có thể chạy song song",
        [("0–2'", "Comfort + Context"), ("2–14'", "Tester tự làm A, B, C · reset mỗi lần", "key"), ("14–18'", "Hỏi so sánh"), ("18–20'", "Ghi Feedback Note")],
        "Mỗi người có <code>prototype-feedback-MaHocVien.md</code> ghi hành vi thật, tách 4 tầng",
        tpl="""1. "Bạn sẽ chọn A, B hay C? Vì sao?"
2. "Khâu nào muốn tự làm, khâu nào giao AI?"
3. "Điểm nào ở phương án đó còn lấn cấn?"
Bị hỏi cách hoạt động → "Theo bạn nó nên hoạt động thế nào?\"""",
        pitfalls=("Facilitator cầm chuột, chỉ tay, giải thích icon.", "Lấp khoảng im lặng.", "Hỏi “Bạn có thích không?”."),
        label="Xong khi",
    ),
    15: short_cp(
        "Chặng 6b · Tổng hợp và chốt Next Change",
        "12:40–13:00 ngày 19 · cả nhóm · ghi vào <code>group-feedback-synthesis.md</code>",
        [("Đặt 3 note cạnh nhau", None), ("Tìm pattern / mâu thuẫn", "First action, breakdown, control"), ("Chốt đúng 1 Next Change", "Kèm dữ kiện", "key"), ("Ghi Still Unproven", None)],
        "3 Feedback Notes độc lập · pattern có lý do hành vi · 1 Next Change · 1 ẩn số còn mở",
        tpl="""OBSERVED        đã làm, đã nói (nguyên văn)
INTERPRETED     nhóm suy đoán vì sao
DECIDED         Next Change
STILL UNPROVEN  chưa đủ dữ liệu""",
        pitfalls=("Chỉ đếm phiếu: “3 người chọn B”.", "Viết “người dùng hoàn toàn đồng ý”, “sẵn sàng ra thị trường”."),
        label="Gate 5",
    ),
    16: """
<h2 class="title">Năm cổng chấm bài</h2>
<table class="data data--compact">
  <thead><tr><th>Cổng</th><th>Đạt</th><th>Chưa đạt</th></tr></thead>
  <tbody>
    <tr><td><b>1</b> Evidence Continuity</td><td>Hypothesis gắn ≥ 1 dữ kiện ngày 17, rõ ẩn số</td><td>Đổi đề; coi ghi chép là bài toán đã giải</td></tr>
    <tr><td><b>2</b> Meaningful Options</td><td>Cùng bài toán, khác rõ cơ chế / mức tự trị</td><td>Chỉ khác màu, bố cục, chữ trên nút</td></tr>
    <tr><td><b>3</b> Human Control</td><td>Rõ 4 trụ cột, luôn có đường phục hồi</td><td>AI tự làm, không dừng, không sửa, không quay lại</td></tr>
    <tr><td><b>4</b> Test-ready</td><td>Người ngoài tự làm cùng task qua A, B, C</td><td>Phải bấm hộ, thuyết minh; một option lấn át</td></tr>
    <tr class="row-key"><td><b>5</b> Learning, Not Praise</td><td>3 note, pattern, 1 Next Change, Still Unproven</td><td>Đếm phiếu; tuyên bố thành công</td></tr>
  </tbody>
</table>
""",
    17: """
<h2 class="title">Dùng AI: được gì, cấm gì</h2>
<div class="dodont">
  <section class="do">
    <h3>Được, khuyến khích</h3>
    <ul>
      <li>Gợi ý cơ chế tương tác Người – AI</li>
      <li>Sinh dữ liệu mẫu, canned AI output, kịch bản Wizard of Oz</li>
      <li>Viết nhanh HTML/CSS/JS cho prototype</li>
      <li>Rà câu hỏi để bỏ từ dẫn dắt</li>
    </ul>
  </section>
  <section class="dont">
    <h3>Nghiêm cấm</h3>
    <ul>
      <li>Bịa trích dẫn, hành vi hay phản hồi của tester</li>
      <li>“Chuốt” ghi chép thô đến mất ranh giới thật / suy diễn</li>
      <li>Viết hộ phần đóng góp cá nhân và bài học</li>
    </ul>
  </section>
</div>
<p class="note">Mọi lần dùng AI ghi vào <code>ai-support-log.md</code>: ai dùng · công cụ · mục đích · AI tạo ra gì · nhóm đã sửa / bác bỏ gì.</p>
""",
    18: """
<h2 class="title">Trước khi nộp</h2>
<div class="grid grid-2">
  <ul class="checklist">
    <li>Repo <code>K5-Track1-Day19-TenNhom</code>, Public, mở ẩn danh được</li>
    <li><code>TEAM.md</code> đủ họ tên + mã học viên</li>
    <li><code>README.md</code> đủ 6 mục, mỗi người tự viết đoạn đóng góp</li>
    <li>Link Figma / prototype / Docs: Anyone with the link can view</li>
    <li>3 file <code>prototype-feedback-MaHocVien.md</code> của 3 phiên thật</li>
    <li><code>group-feedback-synthesis.md</code> + <code>ai-support-log.md</code></li>
  </ul>
  <div class="stack">
    <section class="panel">
      <h3>Hạn nộp (GMT+7)</h3>
      <p class="deadline">{{DEADLINE}}</p>
      <p><b>Mỗi thành viên</b> dán cùng link repo nhóm vào bài <b>Lab Submission</b> của Day 19 trên LMS.</p>
    </section>
    <div class="cta-row">
      <button class="btn-primary" type="button" onclick="window.kickoffLab && window.kickoffLab()">Bắt đầu Chặng 1</button>
    </div>
  </div>
</div>
""",
}


# 0 ── Title ─────────────────────────────────────────────────────────────
slide(
    "Day 18–19: Human-Centered AI Design & Prototype Interview",
    """
<div class="title-slide">
  <div class="title-copy">
    <p class="course"><b>Day 18–19 · Human-Centered AI Design &amp; Prototype Interview</b> · AI20k K5, Track 1 (AI Business &amp; Product), {{SESSION}}, {{SESSION_RANGE}}</p>
    <h1 class="hero">Ba prototype. Ba người thử. Một Next Change.</h1>
    <p class="lede">Bắt đầu từ Hypothesis Problem và Insight Summary ngày 17. Kết thúc với ba micro-prototype Người – AI đối lập nhưng so sánh được, ba phiên thử với người thật và đúng một quyết định thay đổi cho vòng sau.</p>
  </div>
  <figure class="title-proof">
    <figcaption>Đích cuối buổi:</figcaption>
<pre class="code code--big"><span class="c"># repo nhóm K5-Track1-Day19-TenNhom</span>
3 micro-prototype  A · B · C
3 Feedback Notes   mỗi người 1
1 Next Change      cả nhóm</pre>
  </figure>
</div>
<div class="facts">
  <section><h2>Hình thức</h2><p>Nhóm 3 người, 2 buổi lab 11:00–13:00 (ngày 18 và ngày 19). Mỗi người phụ trách một option và dẫn một phiên thử.</p></section>
  <section><h2>Nộp bài</h2><p>Một repo nhóm. Mỗi thành viên dán link repo vào Lab Submission ngày 19.</p></section>
  <section><h2>Hạn nộp</h2><p>{{DEADLINE}} (GMT+7).</p></section>
  <section><h2>Phím</h2><p><kbd>←</kbd> <kbd>→</kbd>: đổi slide. <kbd>D</kbd>: chi tiết. <kbd>N</kbd>: ghi chú.</p></section>
</div>
""",
    notes(
        "Mở đầu buổi học",
        "Hỏi lớp: “Ngày 17 các bạn đã biết người dùng đau ở đâu. Vậy đã biết cách giải nào hợp với họ chưa?”",
        "Nói: hôm nay không tìm vấn đề mới. Ta thử ba cách giải khác nhau với chính những người đã phỏng vấn.",
        "Kết quả mong đợi là một quyết định thiết kế tiếp theo, không phải câu “giải pháp đã được chứng minh”.",
        "Nhắc ngay: ai chưa hẹn lại tester ngày 17 thì nhắn hẹn bây giờ, phiên thử bắt đầu 11:40 ngày 19.",
    ),
)

# 1 ── Merged lab ────────────────────────────────────────────────────────
slide(
    "Một bài lab cho hai ngày",
    """
<h2 class="title">Ngày 18 không có lab riêng: gộp vào lab ngày 19</h2>
<ol class="loop loop--three">
  <li><b>Ngày 17 · Problem</b><span>Problem interview, past story, workaround → Insight Summary, Hypothesis Problem, Parking Lot.</span></li>
  <li><b>Ngày 18 · Lý thuyết</b><span>Design the Experiment (Question – Contrast – Evidence), Human-centered AI design (trust calibration, Act/Ask/Don't act).</span></li>
  <li><b>Ngày 19 · Solution</b><span>3 options → Human–AI design pass → 3 micro-prototype → thử với 3 người → Next Change.</span></li>
</ol>
<div class="grid grid-2">
  <section class="panel">
    <h3>5 tài liệu ngày 17 mở sẵn</h3>
    <ul class="plain">
      <li><b>Insight Summary</b>: tài liệu chính của Chặng 1.</li>
      <li><b>Hypothesis Problem</b> nhóm chốt cuối ngày 17.</li>
      <li><b>3 Practice Notes</b>: tra lại nguyên văn.</li>
      <li><b>Solution Parking Lot</b>: ≥ 5 ý tưởng, nguyên liệu Chặng 2.</li>
      <li><b>Conversation Guide</b>: tra bối cảnh. Hôm nay không lặp lại problem interview.</li>
    </ul>
  </section>
  <section class="panel panel--do">
    <h3>Giữ đúng case ngày 17</h3>
    <p>AI Tutor (chấm nhanh bài nộp) · Đặt vé du lịch (săn vé tự động) · Ví điện tử (chuyển tiền bằng một câu) · App ngân hàng (tự để dành) · Ghi chú (gom việc) · Meeting notes (biên bản và chia việc) · hoặc use case nhóm tự chọn ở ngày 17.</p>
    <p class="cp-ref">Không đổi case vì thấy case khác dễ làm prototype hơn.</p>
  </section>
</div>
""",
    notes(
        "Nói rõ cách nộp",
        "Trên LMS, mục “Lab ngày 18” chỉ là thông báo gộp. Nhóm làm một bài ở section Day 19 và nộp một lần ở Lab Submission ngày 19.",
        "Nhóm nào thiếu tài liệu ngày 17: mở lại repo/tài liệu ngày 17 trước, không viết lại từ trí nhớ.",
        "Câu chốt từ slide ngày 18: evidence về problem không phải evidence về solution.",
    ),
)

# 2 ── Schedule ──────────────────────────────────────────────────────────
slide(
    "Sáu chặng và mốc giờ",
    """
<h2 class="title">Sáu chặng chia vào 2 buổi lab, 11:00–13:00 mỗi ngày</h2>
<table class="data data--compact">
  <thead><tr><th>Ngày</th><th>Giờ</th><th>Chặng</th><th>Câu hỏi trung tâm</th><th>Đầu ra</th><th>Phút</th></tr></thead>
  <tbody>
    <tr><td rowspan="4"><b>18</b></td><td class="num">11:00</td><td><b>1</b> Khoá giả thuyết</td><td>Tiếp tục kiểm chứng Hypothesis Problem nào?</td><td>Câu 5 thành tố + bằng chứng + ẩn số</td><td class="num">15</td></tr>
    <tr><td class="num">11:15</td><td><b>2</b> Ba Solution Options</td><td>Ba cách giải nào chia vai Người – AI khác nhau?</td><td>A/B/C + Comparison Contract + Distance Check</td><td class="num">20</td></tr>
    <tr><td class="num">11:35</td><td><b>3</b> Human–AI Design pass</td><td>Người dùng hiểu, kiểm soát, phục hồi ra sao khi AI sai?</td><td>Human–AI Decision Table</td><td class="num">30</td></tr>
    <tr class="row-key"><td class="num">12:05</td><td><b>4a</b> Dựng prototype (phút 0–55)</td><td>Tối thiểu cần dựng gì để thấy khác biệt?</td><td>Chung context + 3 option đang dựng</td><td class="num">55</td></tr>
    <tr><td rowspan="4"><b>19</b></td><td class="num">11:00</td><td><b>4b</b> Hoàn thiện (phút 55–80)</td><td>Có sửa, hoàn tác, quay lại được chưa?</td><td>3 prototype test-ready</td><td class="num">25</td></tr>
    <tr><td class="num">11:25</td><td><b>5</b> Chuẩn bị thử</td><td>Bối cảnh, nhiệm vụ, hành vi cần quan sát?</td><td>Test Prompt + Observation Focus</td><td class="num">15</td></tr>
    <tr class="row-key"><td class="num">11:40</td><td><b>6a</b> Thử với 3 người</td><td>Họ thao tác ra sao, chọn gì, đánh đổi gì?</td><td>3 Feedback Notes</td><td class="num">60</td></tr>
    <tr><td class="num">12:40</td><td><b>6b</b> Tổng hợp</td><td>Pattern nào, đổi gì tiếp?</td><td>1 Group Next Change</td><td class="num">20</td></tr>
  </tbody>
</table>
<p class="note">Mỗi ngày 120 phút lab, tổng 240 phút đúng như đề. Hạn nộp link repo trên LMS: {{DEADLINE}}.</p>
""",
    notes(
        "Giờ trong buổi",
        "Thời lượng lấy từ đề lab ngày 19: 15 + 20 + 30 + 80 + 15 + 80 = 240 phút, chia vào 2 buổi 120 phút. Chặng 4 (80 phút) cắt đôi: 55 phút cuối ngày 18, 25 phút đầu ngày 19, đúng chỗ đề chuyển từ dựng sang thêm Edit/Undo.",
        "Chặng 6 gồm 60 phút thử và 20 phút tổng hợp, nằm trọn trong ngày 19.",
                "Mốc cứng: 11:40 ngày 19 tester phải có mặt (trực tiếp hoặc online). Cuối ngày 18 nhắc từng nhóm xác nhận lịch với tester.",
        "Timer tự chạy khi mở slide chặng.",
    ),
)

# 3 ── Roles ─────────────────────────────────────────────────────────────
slide(
    "Chia vai trong nhóm",
    """
<h2 class="title">Chia vai: mỗi người một option, mỗi người một phiên thử</h2>
<table class="data">
  <thead><tr><th></th><th>Chặng 1–3</th><th>Chặng 4 · dựng</th><th>Chặng 5–6 · điều phối</th><th>File của riêng mình</th></tr></thead>
  <tbody>
    <tr><td><b>Thành viên 1</b></td><td rowspan="3">Cả nhóm đọc lại Insight Summary, chốt vấn đề, chọn 3 hướng, điền chung Decision Table</td><td>Option A</td><td>Tester 1 thử cả A, B, C</td><td><code>prototype-feedback-MaHocVien.md</code></td></tr>
    <tr><td><b>Thành viên 2</b></td><td>Option B</td><td>Tester 2 thử cả A, B, C</td><td><code>prototype-feedback-MaHocVien.md</code></td></tr>
    <tr><td><b>Thành viên 3</b></td><td>Option C</td><td>Tester 3 thử cả A, B, C</td><td><code>prototype-feedback-MaHocVien.md</code></td></tr>
  </tbody>
</table>
<div class="grid grid-2">
  <section class="panel">
    <h3>Chặng 4 làm song song nhưng dùng chung</h3>
    <p>Màn hình bối cảnh (context screen), dữ liệu mẫu (data fixture) và bộ linh kiện giao diện. 15 phút cuối bấm thử chéo bài của nhau.</p>
  </section>
  <section class="panel">
    <h3>Sau ba phiên</h3>
    <p>Cả nhóm điền Group Feedback Synthesis, chốt một Next Change. Mỗi người tự viết đoạn đóng góp của mình trong <code>README.md</code>.</p>
  </section>
</div>
""",
    notes(
        "Việc của coach",
        "Đi một vòng: mỗi nhóm đã ghi ai phụ trách A, B, C chưa?",
        "Nhóm thiếu người (2 người): hỏi giảng viên cách xử lý; đề gốc viết cho nhóm 3 người.",
        "Nhắc: người dựng A vẫn cho tester của mình thử đủ A, B và C.",
    ),
)

# 4 ── Iron rules ────────────────────────────────────────────────────────
slide(
    "Bảy luật thép",
    """
<h2 class="title">Bảy luật thép của bài lab</h2>
<ol class="plain">
  <li><b>Một Hypothesis Problem duy nhất.</b> A, B, C cùng giải một vấn đề, cùng Target User, cùng Situation.</li>
  <li><b>Ba cơ chế, không phải ba phiên bản giao diện.</b> Màu, phông, wording, vị trí nút không tạo thành ba option.</li>
  <li><b>Rạch ròi Người – AI.</b> Người làm bước nào, AI làm bước nào, ai quyết cuối cùng ở khoảnh khắc then chốt.</li>
  <li><b>Test-ready micro-prototype.</b> 2–3 màn hình cho một critical interaction. Không full product, không login, không API thật.</li>
  <li><b>Mỗi tester thử cả A/B/C</b> theo thứ tự luân phiên để so sánh đánh đổi.</li>
  <li><b>Fact-First.</b> Ghi điều người dùng làm, bấm, nói, ngập ngừng. Không ghi chung chung “thích B” khi không có hành vi và lý do.</li>
  <li><b>No Premature Validation.</b> Ba phiên thử không đủ để khẳng định giá trị sản phẩm hay nhu cầu thị trường.</li>
</ol>
""",
    notes(
        "Câu hỏi gợi ý",
        "“Nếu bỏ hết hình đi, ba option của nhóm còn khác nhau không?” (luật 2)",
        "“Ai trong option C là người bấm nút cuối cùng?” (luật 3)",
        "Luật 7 là luật nhóm hay vi phạm nhất khi viết README.",
    ),
)

# 5 ── Repo ──────────────────────────────────────────────────────────────
slide(
    "Repo nhóm: tên và cấu trúc",
    f"""
<h2 class="title">Repo nhóm: tên đúng, đủ 7 file</h2>
<div class="grid grid-2">
  <section class="panel">
    <h3>Tên repo</h3>
<pre class="code code--wrap">K5-Track1-Day19-TenNhom</pre>
    <p><code>TenNhom</code> là tên nhóm ghi ở dòng <b>Tên nhóm</b> đầu bài lab (dùng tiếp tên nhóm từ ngày 17), viết không dấu, không khoảng trắng. Ví dụ nhóm “Sao Mai” → <code>K5-Track1-Day19-SaoMai</code>. Bài gộp ngày 18–19 nhưng tên vẫn là <code>Day19</code>.</p>
    <ol class="plain">
      <li>Một người tạo repo Public, bật README.</li>
      <li><b>Settings → Collaborators</b>: mời hai bạn còn lại.</li>
      <li>Tạo khung 7 file, push.</li>
    </ol>
  </section>
  <section class="panel">
    <h3>Cấu trúc</h3>
    <ul class="plain">
      <li><code>TEAM.md</code>: tên nhóm, họ tên, mã học viên.</li>
      <li><code>README.md</code>: báo cáo nhóm 6 mục.</li>
      <li><code>three-option-design-sheet.md</code>: Hypothesis, Contract, Distance Check, Decision Table (hoặc link Figma/Doc).</li>
      <li><code>prototype-link.md</code>: link A/B/C.</li>
      <li><code>prototype-feedback-MaHocVien.md</code>: mỗi thành viên một file.</li>
      <li><code>group-feedback-synthesis.md</code>: 3 phiên, Next Change.</li>
      <li><code>ai-support-log.md</code>: ai dùng AI vào việc gì.</li>
    </ul>
  </section>
</div>
{anti("Repo Private hoặc link Figma/Docs chưa mở quyền xem.", "Đưa họ tên đầy đủ, số điện thoại, ảnh của tester lên repo Public: dùng Tester 1/2/3 + bối cảnh.")}
""",
    notes(
        "Khi nào tạo repo",
        "Đề không dành giờ riêng cho việc tạo repo. Gợi ý: một bạn tạo repo trong lúc nhóm đọc Insight Summary ở Chặng 1.",
        "Tên repo và cấu trúc lấy nguyên từ mục “Nộp bài và tiêu chí đánh giá” của đề ngày 19.",
    ),
)

# 6 ── Stage 1 ───────────────────────────────────────────────────────────
slide(
    "Chặng 1: Khoá giả thuyết",
    f"""
<h2 class="title">Chặng 1: khoá giả thuyết từ Insight Summary</h2>
{meta(when="11:00–11:15 ngày 18", who="Cả nhóm", write="<code>three-option-design-sheet.md</code>", out="Hypothesis Problem 5 thành tố")}
<div class="cp-layout">
  <div class="stack">
<pre class="code code--wrap">Khi [Situation — tình huống cụ thể],
[User — người dùng mục tiêu] gặp khó khi
[Job — việc cần làm] bởi vì
[Barrier — rào cản cốt lõi], dẫn đến
[Consequence — hậu quả].

- Bằng chứng từ ngày 17 (trích Insight Summary): ...
- Ẩn số then chốt chưa được chứng minh: ...</pre>
  </div>
  <div class="stack">
    {coach(
        "5 phút: một người đọc to ba insight và kết luận ngày 17.",
        "Trả lời: insight nào là điểm tựa? Ẩn số nào buổi thử phải trả lời?",
        "10 phút: viết câu 5 thành tố, trích bằng chứng nguyên văn.",
    )}
    {anti(
        "Tự nghĩ ra vấn đề mới không liên quan ngày 17.",
        "Coi Insight Summary là bằng chứng bài toán đã được chứng minh.",
    )}
    {check("Gate 1 · Evidence Continuity: đủ 5 thành tố, ≥ 1 bằng chứng từ Insight Summary, 1 ẩn số cần buổi thử trả lời.")}
  </div>
</div>
""",
    notes(
        "Câu hỏi gợi ý",
        "“Câu nào trong Insight Summary là lời người dùng nói thật, câu nào là nhóm suy ra?”",
        "“Nếu buổi thử chỉ trả lời được một câu hỏi, đó là câu gì?” Đây chính là ẩn số.",
    ),
    cp="1",
    minutes=15,
    label="Chặng 1 · Giả thuyết",
)

# 7 ── Stage 2 ───────────────────────────────────────────────────────────
slide(
    "Chặng 2: Ba Solution Options",
    f"""
<h2 class="title">Chặng 2: ba Solution Options đối lập</h2>
{meta(when="11:15–11:35 ngày 18", who="Cả nhóm", write="<code>three-option-design-sheet.md</code>", out="Option A/B/C + Comparison Contract + Distance Check")}
<div class="cp-layout">
  <div class="stack">
    <table class="data data--compact">
      <thead><tr><th>Mức tự trị</th><th>Người – AI</th></tr></thead>
      <tbody>
        <tr><td><b>Thấp</b> · In-line Copilot / User-led</td><td>Người chủ động; AI gợi ý tại chỗ khi được yêu cầu</td></tr>
        <tr><td><b>Vừa</b> · Modal Workspace / Co-creation</td><td>AI phác thảo bản nháp; người chỉnh sửa sâu</td></tr>
        <tr><td><b>Cao</b> · Autonomous Agent / AI-initiated with review</td><td>AI tự phát hiện, tự thực thi; người giám sát, duyệt, can thiệp</td></tr>
      </tbody>
    </table>
    <section class="panel">
      <h3>Comparison Contract</h3>
      <p><b>Giữ nguyên (70%):</b> Target User · Situation · Task · Desired Outcome · Content/Data Fixture.</p>
      <p><b>Khác nhau (30%):</b> Solution Mechanism · User Action · AI Action · Trigger · Primary Trade-off.</p>
    </section>
  </div>
  <div class="stack">
    {coach(
        "Mở Solution Parking Lot, chọn 3 hướng. Không nghĩ danh sách mới từ đầu.",
        "Chỉ thêm hướng mới khi Parking Lot cùng một cơ chế, chỉ khác giao diện, hoặc thiếu hướng User-led / Human Escalation.",
        "Một hướng mới phải đổi ít nhất một quyết định nền: trigger, mechanism, AI role, user role, recovery.",
        "Viết Distance Check: A khác B, B khác C, A khác C ở chỗ… (không nhắc màu, bố cục, chữ).",
    )}
    {anti(
        "Ba option là một ý tưởng vẽ ba màu.",
        "Dựng một option quá tệ để “ép” hai option kia thắng.",
    )}
    {check("Gate 2 · Meaningful Options: cùng user, task, đích đến; khác rõ cơ chế hoặc cách chia quyền Người – AI.")}
  </div>
</div>
""",
    notes(
        "Từ slide ngày 18",
        "Standard (gần mặc định) · Standard++ (đổi một cơ chế) · Wild (bỏ một giả định nền nhưng vẫn credible). Không phải thứ hạng tốt–xấu.",
        "Nghiên cứu Dow và cộng sự (2010) trong slide: làm song song nhiều bản cho kết quả tốt hơn làm lần lượt; góp ý nghe thành “bản nào tốt hơn ở điểm này”.",
        "Gợi ý teardown: nhóm kế thừa nguyên lý chia quyền Người – AI của sản phẩm tốt, không sao chép tính năng bề mặt.",
    ),
    cp="2",
    minutes=20,
    label="Chặng 2 · 3 Options",
)

# 8 ── Worked example ────────────────────────────────────────────────────
slide(
    "Ví dụ AI Tutor",
    """
<h2 class="title">Worked example: AI Tutor Solution Experiment (slide ngày 18)</h2>
<div class="grid grid-2">
  <section class="panel">
    <h3>Question</h3>
    <p>Sau lần sai thứ hai, learner muốn AI chờ, hỏi hay chủ động hỗ trợ?</p>
    <h3>Constants</h3>
    <p>Cùng learner, situation, task, content và outcome.</p>
  </section>
  <section class="panel">
    <h3>Contrast</h3>
    <p>A user-led · B collaborative · C proactive.</p>
    <h3>Evidence to watch</h3>
    <p>Hành động đầu tiên · evidence đọc hay bỏ qua · correction · recovery.</p>
  </section>
</div>
<table class="data data--compact">
  <thead><tr><th></th><th>A · User-led</th><th>B · Collaborative</th><th>C · Proactive</th></tr></thead>
  <tbody>
    <tr><td>Trigger</td><td>Learner tự mở Help</td><td>AI hỏi khi thấy dấu hiệu</td><td>AI tự phát hiện, tự mở</td></tr>
    <tr><td>User quyết gì</td><td>Chọn loại trợ giúp</td><td>Xác nhận hoặc sửa chẩn đoán</td><td>Duyệt, bỏ qua hoặc sửa</td></tr>
    <tr><td>Đánh đổi</td><td>Phải tự biết mình cần gì</td><td>Thêm một bước hỏi–đáp</td><td>Dễ gián đoạn, dễ bị nghi</td></tr>
  </tbody>
</table>
<p class="note">Kết quả mong đợi là một next design decision, không phải tuyên bố “validated”.</p>
""",
    notes(
        "Cách dùng ví dụ",
        "Chiếu khi nhóm kẹt ở Distance Check. Đây là ví dụ đối chiếu cấu trúc, không phải đáp án cho case khác.",
        "Nhóm làm case AI Tutor: nhắc không chép nguyên ba option này, phải xuất phát từ insight ngày 17 của chính nhóm.",
    ),
)

# 9 ── Stage 3 ───────────────────────────────────────────────────────────
slide(
    "Chặng 3: Human–AI Design pass",
    f"""
<h2 class="title">Chặng 3: Human–AI Decision Table cho điểm tương tác then chốt</h2>
{meta(when="11:35–12:05 ngày 18", who="Cả nhóm", write="<code>three-option-design-sheet.md</code>", out="Bảng 4 trụ cột × 3 option")}
<table class="data data--compact">
  <thead><tr><th>Trụ cột</th><th>Câu hỏi cho từng option</th><th>Cách thể hiện trên giao diện</th></tr></thead>
  <tbody>
    <tr><td><b>1 · Expectation</b></td><td>Trước khi bấm, user hiểu đúng AI sắp làm gì, làm tốt gì, <b>không</b> làm được gì?</td><td>Ghi chú dưới ô nhập, nhãn ngắn, ví dụ input mẫu</td></tr>
    <tr><td><b>2 · Role &amp; Agency</b></td><td>Act, Ask hay Don't Act ở khoảnh khắc then chốt? Sai thì mất gì, có dễ thấy không?</td><td>Act: format, gắn tag · Ask: gửi email cần duyệt · Don't Act: sinh mạng, pháp lý, tiền, cảm xúc</td></tr>
    <tr><td><b>3 · Evidence &amp; Uncertainty</b></td><td>AI dựa vào đâu? Khi không chắc thì “ngập ngừng” thế nào?</td><td>Trích nguồn, highlight đoạn gốc; badge “Độ tự tin: Trung bình”, viền cảnh báo</td></tr>
    <tr><td><b>4 · Control &amp; Recovery</b></td><td>User can thiệp và quay lại làm tay thế nào, không mất dữ liệu?</td><td>Preview · Edit · Reject · Stop · Undo · fallback thủ công</td></tr>
  </tbody>
</table>
<div class="grid grid-2">
  {anti("AI tự thực thi việc quan trọng, user không hiểu vì sao, không có nút dừng, không quay lại được.", "Vẽ cả ứng dụng hoặc đẻ thêm màn hình cho từng tiêu chí lý thuyết.")}
  {check("Gate 3 · Human Control: cả 3 option rõ người làm gì, AI làm gì; agency cân với chi phí khi sai; luôn có ít nhất một đường sửa hoặc khôi phục.")}
</div>
""",
    notes(
        "Từ slide Human-centered AI Design",
        "Trust calibration = Expectation + Explainability + Control. Tránh overtrust (giao quá nhiều, bỏ kiểm tra) và distrust (không dám dùng).",
        "“Don't let your UI write a check that your AI can't cash.” (Eytan Adar, 2018)",
        "Chọn mức tự chủ theo độ chắc chắn và chi phí khi sai (Horvitz, Mixed-Initiative, CHI 1999).",
        "Nếu giải pháp học từ phản hồi: Like/Dislike có đổi ngay trong phiên không? Dữ liệu cá nhân nào vào mô hình, có nút rút quyền/xoá không?",
    ),
    cp="3",
    minutes=30,
    label="Chặng 3 · Design pass",
)

# 10 ── Stage 4a (Day 18) ───────────────────────────────────────────────
slide(
    "Chặng 4a: Dựng 3 micro-prototype (ngày 18)",
    f"""
<h2 class="title">Chặng 4a (ngày 18): dựng ba micro-prototype trên chung bối cảnh</h2>
{meta(when="12:05–13:00 ngày 18 · phút 0–55 của Chặng 4", who="TV1 → A · TV2 → B · TV3 → C", write="<code>prototype-link.md</code>", out="3 option đang dựng, chung 70% bối cảnh")}
<div class="cp-layout">
  <div class="stack">
    <table class="data data--compact">
      <thead><tr><th>Phút</th><th>Giờ</th><th>Ai</th><th>Việc</th></tr></thead>
      <tbody>
        <tr><td class="num">0–10</td><td class="num">12:05</td><td>Cả nhóm</td><td>Chốt Common Context, Content Fixture, nhiệm vụ chung</td></tr>
        <tr class="row-key"><td class="num">10–55</td><td class="num">12:15</td><td>Từng người</td><td>Dựng option của mình bằng chung linh kiện và dữ liệu</td></tr>
      </tbody>
    </table>
    <section class="panel">
      <h3>Ba màn cho mỗi option</h3>
      <p><b>1 · Common Context</b>: giống hệt ở A/B/C. <b>2 · Critical Interaction</b>: điểm khác duy nhất. <b>3 · Result / User Decision</b>: duyệt, sửa, hoàn tác, thoát.</p>
    </section>
  </div>
  <div class="stack">
    {coach(
        "Được dùng: Figma, Framer, HTML/CSS/JS, giấy, canned AI output, Wizard of Oz (không lên tiếng giải thích).",
        "Chuẩn bị ít nhất một output AI chưa đúng hoặc chưa chắc để xem user sửa thế nào.",
        "Trước 13:00: lưu link từng option vào <code>prototype-link.md</code> và push.",
    )}
    {anti(
        "Nối API thật, chạy model, làm đăng nhập, onboarding, cài đặt, responsive.",
        "Lorem ipsum thay vì dữ liệu mẫu đủ thật để ra quyết định.",
        "Mỗi người tự làm màn bối cảnh và dữ liệu riêng.",
    )}
    {check("Ba option mở được từ cùng màn bối cảnh, cùng dữ liệu mẫu, cùng nhiệm vụ?")}
  </div>
</div>
""",
    notes(
        "Việc của coach trong Chặng 4a",
        "Phút 10 (12:15): đi một vòng, kiểm ba người có dùng chung màn bối cảnh và dữ liệu mẫu chưa.",
        "12:50: nhắc lưu link vào repo và hẹn tester cho 11:40 ngày 19.",
    ),
    cp="4",
    minutes=55,
    label="Chặng 4a · Dựng",
)

# 11 ── Day break ────────────────────────────────────────────────────────
slide(
    "Hết ngày 18 → ngày 19",
    SHORT[11],
    notes(
        "Cuối ngày 18 / đầu ngày 19",
        "Cuối ngày 18: chiếu slide này, mỗi nhóm tự đánh dấu checklist bên trái.",
        "Đầu ngày 19: mở lại slide này 1–2 phút, rồi sang Chặng 4b để timer chạy.",
        "Đề không quy định làm thêm ngoài giờ giữa hai buổi. Nhóm có được hoàn thiện ở nhà hay không: theo thông báo của giảng viên.",
    ),
    done=4,
)

# 12 ── Stage 4b (Day 19) ───────────────────────────────────────────────
slide(
    "Chặng 4b: Hoàn thiện và thử chéo (ngày 19)",
    f"""
<h2 class="title">Chặng 4b (ngày 19): hoàn thiện điểm kiểm soát và thử chéo</h2>
{meta(when="11:00–11:25 ngày 19 · phút 55–80 của Chặng 4", who="Từng người, rồi đổi máy", write="<code>prototype-link.md</code>", out="3 prototype test-ready")}
<div class="cp-layout">
  <div class="stack">
    <table class="data data--compact">
      <thead><tr><th>Phút</th><th>Giờ</th><th>Ai</th><th>Việc</th></tr></thead>
      <tbody>
        <tr><td class="num">55–65</td><td class="num">11:00</td><td>Từng người</td><td>Thêm Edit, Undo, evidence, cảnh báo độ bất định</td></tr>
        <tr class="row-key"><td class="num">65–75</td><td class="num">11:10</td><td>Đổi máy</td><td>TV1 thử B/C · TV2 thử A/C · TV3 thử A/B</td></tr>
        <tr><td class="num">75–80</td><td class="num">11:20</td><td>Cả nhóm</td><td>Chốt thứ tự A/B/C, link công khai, nút Reset</td></tr>
      </tbody>
    </table>
<pre class="code code--wrap"><span class="c"># ghi chú cho facilitator, người thử không thấy</span>
Option [A/B/C]
We expect the tester to: ...
Watch for: ...
Do not explain: ...</pre>
  </div>
  <div class="stack">
    {coach(
        "Test-ready: tự vận hành · chung điểm xuất phát · dữ liệu chân thực · thấy điểm phục hồi · có Reset.",
        "Viết ghi chú facilitator cho từng option, để ngoài vùng người thử nhìn thấy.",
        "Mở link ở cửa sổ ẩn danh để chắc người ngoài mở được.",
    )}
    {anti(
        "Không có nút sửa, hoàn tác hay quay lại khi AI sai.",
        "Một option trau chuốt vượt trội làm lu mờ hai option còn lại.",
        "Link Figma/Docs chưa mở quyền xem.",
    )}
    {check("Gate 4 · Test-ready: người ngoài nhóm tự mở link, tự làm cùng task qua A, B, C và quay về điểm đầu mà không ai giải thích hay bấm hộ.")}
  </div>
</div>
""",
    notes(
        "Việc của coach trong Chặng 4b",
        "11:10: nhắc đổi máy thử chéo. Nhóm nào bỏ bước này thường kẹt ở phiên thử.",
        "Kiểm lại: tester 11:40 đã tới hoặc đã sẵn sàng online chưa.",
    ),
    cp="5",
    minutes=25,
    label="Chặng 4b · Hoàn thiện",
)

# 13 ── Stage 5 ──────────────────────────────────────────────────────────
slide(
    "Chặng 5: Chuẩn bị kịch bản thử",
    f"""
<h2 class="title">Chặng 5: câu mở đầu, nhiệm vụ và 7 hành vi cần quan sát</h2>
{meta(when="11:25–11:40 ngày 19", who="Mỗi người", write="Đầu file <code>prototype-feedback-MaHocVien.md</code>", out="Context Question + Outcome Task")}
<div class="cp-layout">
  <div class="stack">
<pre class="code code--wrap">Context Question (≤ 2 phút):
"Gần đây bạn có từng gặp khó khăn khi ... không?"

Outcome Task (chỉ đích, không chỉ đường):
"Trong tình huống này, bạn hãy thử dùng từng phương án để ..."</pre>
    <table class="data data--compact">
      <thead><tr><th>Hành vi</th><th>Để biết</th></tr></thead>
      <tbody>
        <tr><td>First Action</td><td>Giao diện có tự chỉ điểm bắt đầu không</td></tr>
        <tr><td>Hesitation (&gt; 3 giây)</td><td>Chữ, nhãn nút, bước nào khó hiểu</td></tr>
        <tr><td>Evidence Read / Ignored</td><td>Có kiểm chứng hay tin mù quáng</td></tr>
        <tr><td>Misunderstanding</td><td>Expectation đặt sai ở đâu</td></tr>
        <tr><td>Help Needed</td><td>Số lần quay sang hỏi facilitator</td></tr>
        <tr><td>Correction / Recovery</td><td>Có tìm thấy Edit, Undo hay bế tắc</td></tr>
        <tr><td>Selected Option &amp; Trade-off</td><td>Chọn gì, hy sinh điều gì</td></tr>
      </tbody>
    </table>
  </div>
  <div class="stack">
    {coach(
        "Cùng một task cho cả A, B, C.",
        "Ba phiên dùng ba thứ tự khác nhau, ví dụ A→B→C, B→C→A, C→A→B.",
        "Tester chưa từng gặp bối cảnh này: vẫn cho thử để tìm chỗ gãy, nhưng không dùng để khẳng định giá trị sản phẩm.",
    )}
    {anti(
        "“Bạn bấm nút xanh này rồi gõ vào đây nhé.”",
        "Đổi đề bài giữa các option.",
    )}
  </div>
</div>
""",
    notes(
        "Từ slide Prototype Interview",
        "Relevant story tạo mindset; task tạo behavior. Hai bước liên tiếp, không phải hai lựa chọn.",
        "Problem interview (ngày 17): user kể, interviewer im để nghe. Prototype interview: user làm, interviewer im để quan sát.",
    ),
    cp="6",
    minutes=15,
    label="Chặng 5 · Kịch bản",
)

# 14 ── Stage 6a ─────────────────────────────────────────────────────────
slide(
    "Chặng 6a: Thử A/B/C với 3 người",
    f"""
<h2 class="title">Chặng 6a: ba phiên thử, mỗi phiên 20 phút</h2>
{meta(when="11:40–12:40 ngày 19", who="Mỗi người dẫn phiên với tester ngày 17 của mình", write="<code>prototype-feedback-MaHocVien.md</code>", out="3 Feedback Notes")}
<div class="cp-layout">
  <div class="stack">
    <table class="data data--compact">
      <thead><tr><th>Phút</th><th>Nhịp</th><th>Facilitator</th></tr></thead>
      <tbody>
        <tr><td class="num">0–2</td><td>Comfort + Context</td><td>Opening Script, một Context Question</td></tr>
        <tr class="row-key"><td class="num">2–14</td><td>Task + Observe</td><td>Tester tự làm A, B, C (~4 phút/option). Reset về điểm đầu trước mỗi option. Im lặng ghi hành vi.</td></tr>
        <tr><td class="num">14–18</td><td>Compare</td><td>Ba câu so sánh</td></tr>
        <tr><td class="num">18–20</td><td>Ghi chép</td><td>Hoàn thiện note, tách 4 tầng</td></tr>
      </tbody>
    </table>
    <p class="note"><b>Opening:</b> “Nhóm mình đang thử ba phương án tương tác Người – AI, không kiểm tra năng lực của bạn. Không có đúng sai. Bạn cứ tự thao tác và nói to suy nghĩ; mình chỉ quan sát.”</p>
    <p class="note"><b>So sánh:</b> Chọn A, B hay C, vì sao? · Khâu nào muốn tự làm, khâu nào giao AI? · Điểm nào còn lấn cấn? · Khi nào bạn muốn phương án khác?</p>
  </div>
  <div class="stack">
    {coach(
        "Chỉ tester chạm chuột, bàn phím. Không chỉ tay vào màn hình.",
        "Không giải thích icon, không lấp khoảng im lặng.",
        "Bị hỏi “cái này hoạt động thế nào?” → “Theo bạn nó nên hoạt động thế nào?”",
        "Chỉ khi tắc: “Bạn cứ nói to suy nghĩ” · “Bạn định làm gì tiếp?” · “Nên phản hồi thế nào thì bạn yên tâm?”",
    )}
    {anti(
        "Hỏi “Bạn có thích không?”.",
        "Chỉ mang option mình dựng đi thử.",
        "Ghi “tester thích B” mà không có hành vi đi kèm.",
    )}
    {check("Note có đủ: First Action · Hesitation · Evidence Checking · Control &amp; Recovery · Selected Option · Trade-offs · Counter-evidence, rồi 4 tầng Observed / Interpreted / Decided / Still Unproven.")}
  </div>
</div>
""",
    notes(
        "Việc của coach trong 6a",
        "Ba phiên có thể chạy song song nếu đủ chỗ. Đi quanh, chú ý facilitator nào đang cầm chuột hoặc giải thích.",
        "Độ tin cậy (slide ngày 19): việc đã xảy ra > lời nói tại chỗ > giải thích khi được hỏi > dự đoán về bản thân. Một hành động nặng hơn mười câu dự đoán.",
        "Tester vắng: báo giảng viên; không để AI hay bạn cùng nhóm đóng vai tester rồi ghi như người thật.",
    ),
    cp="7",
    minutes=60,
    label="Chặng 6a · Thử A/B/C",
)

# 15 ── Stage 6b ─────────────────────────────────────────────────────────
slide(
    "Chặng 6b: Tổng hợp và Next Change",
    f"""
<h2 class="title">Chặng 6b: Group Feedback Synthesis, chốt một Next Change</h2>
{meta(when="12:40–13:00 ngày 19", who="Cả nhóm", write="<code>group-feedback-synthesis.md</code>", out="1 Next Change + Still Unproven")}
<div class="cp-layout">
  <div class="stack">
    <table class="data data--compact">
      <thead><tr><th>Đối chiếu</th><th>Tester 1</th><th>Tester 2</th><th>Tester 3</th><th>Pattern / đối lập</th></tr></thead>
      <tbody>
        <tr><td>First Action</td><td></td><td></td><td></td><td></td></tr>
        <tr><td>Major Breakdown</td><td></td><td></td><td></td><td></td></tr>
        <tr><td>Control Taken</td><td></td><td></td><td></td><td></td></tr>
        <tr><td>Selected Option</td><td>Option …</td><td>Option …</td><td>Option …</td><td></td></tr>
        <tr><td>Key Trade-off</td><td></td><td></td><td></td><td></td></tr>
      </tbody>
    </table>
<pre class="code code--wrap">- Đúng MỘT Next Change cho vòng sau: ...
- Dữ kiện từ 3 phiên dẫn tới quyết định này: ...
- Điều vẫn Still Unproven: ...</pre>
  </div>
  <div class="stack">
    {coach(
        "Đặt 3 Feedback Notes cạnh nhau trước khi bàn.",
        "Tìm điểm lặp lại và điểm mâu thuẫn, kèm lý do hành vi.",
        "Kết luận được phép: “Người dùng đã [hành vi], gặp trở ngại ở [điểm], nên vòng sau nhóm sẽ [Next Change].”",
        "Hoàn thiện repo; mỗi người kiểm file feedback và đoạn đóng góp của mình.",
    )}
    {anti(
        "Chỉ đếm phiếu “3 người đều chọn B”.",
        "“100% người dùng hài lòng”, “sẵn sàng thương mại hoá”.",
        "Chốt nhiều Next Change cùng lúc.",
    )}
    {check("Gate 5 · Learning, Not Praise: 3 note độc lập · pattern hoặc mâu thuẫn · 1 Next Change cụ thể · 1 ẩn số Still Unproven.")}
  </div>
</div>
""",
    notes(
        "Câu hỏi gợi ý",
        "“Hành vi nào làm nhóm bất ngờ nhất?” (counter-evidence)",
        "“Nếu chỉ được sửa một thứ trước vòng thử sau, sửa gì, và dữ kiện nào ủng hộ?”",
        "Một vòng feedback cho biết bước tiếp theo, không cho câu trả lời cuối.",
    ),
    cp="8",
    minutes=20,
    label="Chặng 6b · Next Change",
)

# 16 ── Rubric ───────────────────────────────────────────────────────────
slide(
    "Năm cổng chấm bài",
    """
<h2 class="title">Năm cổng đánh giá chất lượng lab</h2>
<table class="data data--compact">
  <thead><tr><th>Cổng</th><th>Chặng</th><th>Đạt chuẩn</th><th>Dấu hiệu chưa đạt</th></tr></thead>
  <tbody>
    <tr><td><b>1 · Evidence Continuity</b></td><td>1</td><td>Hypothesis gắn chặt với ít nhất một dữ kiện thật từ ngày 17, chỉ rõ ẩn số chưa biết.</td><td>Tự ý đổi đề; coi ghi chép phỏng vấn sơ khởi là bài toán đã giải xong.</td></tr>
    <tr><td><b>2 · Meaningful Options</b></td><td>2</td><td>A, B, C giải cùng bài toán nhưng phân kỳ rõ về cơ chế hoặc mức tự trị Người – AI.</td><td>Chỉ khác màu, bố cục, phông chữ, chữ trên nút.</td></tr>
    <tr><td><b>3 · Human Control</b></td><td>3</td><td>Cả ba rõ 4 trụ cột và luôn có đường thoát hiểm / phục hồi khi AI sai.</td><td>AI tự hành động, user không hiểu vì sao, không dừng, không sửa, không quay lại.</td></tr>
    <tr><td><b>4 · Test-ready</b></td><td>4</td><td>Người ngoài tự mở link, tự hoàn thành cùng task qua A, B, C mà không cần mớm lời.</td><td>Facilitator bấm hộ, thuyết minh liên tục; một option lung linh lấn át.</td></tr>
    <tr class="row-key"><td><b>5 · Learning, Not Praise</b></td><td>6</td><td>Đủ 3 Feedback Notes độc lập, có quy luật lặp lại, một Next Change sắc bén, rõ Still Unproven.</td><td>Chỉ đếm “3 người thích B”; vội tuyên bố thành công, sẵn sàng bán.</td></tr>
  </tbody>
</table>
<p class="note">Đề không ghi thang điểm số; chấm theo 5 cổng này và checklist nộp bài.</p>
""",
    notes(
        "Cách dùng",
        "Bảng lấy nguyên từ mục “Bảng 5 Cổng Đánh Giá Chất Lượng Lab” của đề ngày 19.",
        "Đề không có điểm số từng cổng. Nếu giảng viên công bố thang điểm, cập nhật slide này trong <code>content/build_content.py</code>.",
    ),
    done=8,
)

# 17 ── AI rules ─────────────────────────────────────────────────────────
slide(
    "Quy tắc dùng AI",
    """
<h2 class="title">Dùng AI minh bạch và liêm chính học thuật</h2>
<div class="dodont">
  <section class="do">
    <h3>Được phép, khuyến khích</h3>
    <ul>
      <li>Gợi ý cơ chế tương tác Người – AI sáng tạo, tình huống đối thoại mẫu.</li>
      <li>Sinh dữ liệu mẫu (synthetic/dummy) chân thực cho bài thử.</li>
      <li>Soạn canned AI output hoặc kịch bản Wizard of Oz.</li>
      <li>Viết nhanh HTML/CSS/JS hoặc component trong công cụ prototype.</li>
      <li>Rà câu hỏi phỏng vấn để bỏ từ dẫn dắt, mớm lời.</li>
    </ul>
  </section>
  <section class="dont">
    <h3>Nghiêm cấm</h3>
    <ul>
      <li>Bịa trích dẫn, bịa hành vi quan sát, làm giả phản hồi của tester.</li>
      <li>“Chuốt” dữ liệu phỏng vấn thô đến mức xoá ranh giới giữa lời thật và suy diễn.</li>
      <li>Viết thay phần đóng góp cá nhân và phần bài học (reflection).</li>
    </ul>
  </section>
</div>
<pre class="code code--wrap"><span class="c"># ai-support-log.md</span>
| Ai dùng | Công cụ | Mục đích | AI tạo ra gì | Nhóm đã sửa / bác bỏ gì |</pre>
""",
    notes(
        "Nhắc lớp",
        "Mục 6 của README tóm tắt AI Support Log: công cụ, ai dùng, AI giúp khâu nào, nhóm sửa lỗi nào của AI.",
        "Dùng AI đóng vai người dùng để thử nháp thì được, nhưng không được ghi kết quả đó như phiên thử với người thật.",
    ),
    done=8,
)

# 18 ── Submit ───────────────────────────────────────────────────────────
slide(
    "Checklist nộp bài",
    """
<h2 class="title">Checklist nộp bài</h2>
<div class="grid grid-2">
  <div>
    <h3 class="sub">README.md có đủ 6 mục:</h3>
    <ol class="plain">
      <li>Case của nhóm (giữ từ ngày 17).</li>
      <li>Hypothesis Problem 5 thành tố.</li>
      <li>Three Solution Options + link prototype.</li>
      <li>Đóng góp của từng thành viên (họ tên, mã, option, phần Decision Table, hỗ trợ đồng đội).</li>
      <li>Dữ liệu kiểm thử &amp; bài học: từng phiên, bảng tổng hợp, Next Change, Still Unproven.</li>
      <li>AI Support Log tóm tắt.</li>
    </ol>
    <h3 class="sub">Kiểm trước khi nộp:</h3>
    <ul class="checklist">
      <li>Tên repo <code>K5-Track1-Day19-TenNhom</code>, Public.</li>
      <li>Mọi link: Anyone with the link can view.</li>
      <li>A/B/C chung 70% bối cảnh.</li>
      <li>3 phiên thật với 3 người ngày 17, mỗi người một file feedback.</li>
    </ul>
  </div>
  <div class="stack">
    <section class="panel">
      <h3>Hạn nộp (GMT+7)</h3>
      <p class="deadline">{{DEADLINE}}</p>
      <p><b>Mỗi thành viên</b> dán link repo nhóm vào bài <b>Lab Submission: Nộp link repo GitHub</b> trong section Day 19 trên LMS.</p>
      <p>Link dạng <code>https://github.com/ten-github/K5-Track1-Day19-SaoMai</code>.</p>
    </section>
    <div class="cta-row">
      <button class="btn-primary" type="button" onclick="window.kickoffLab && window.kickoffLab()">Bắt đầu Chặng 1: Khoá giả thuyết</button>
    </div>
  </div>
</div>
""",
    notes(
        "Lời dặn cuối",
        "Bấm nút để về Chặng 1 và bắt đầu.",
        "Bài “Lab ngày 18” trên LMS chỉ là thông báo gộp, không nộp ở đó.",
        "Runbook cho học viên: codelab “Lab 18–19 — Human-Centered AI Design &amp; Prototype Interview” trên AI Codelabs (đang ở dạng draft).",
    ),
    done=8,
)

out = pathlib.Path(__file__).resolve().parent.parent / "app/src/slides/content.json"
out.write_text(json.dumps(S, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"wrote {len(S)} slides -> {out}")
