# -*- coding: utf-8 -*-
"""Tạo data/hk1.json – Ôn tập kiểm tra cuối học kì I (Tiếng Anh 11).
Chạy: python3 tools/build_hk1.py
Lưu ý: tiến độ lưu theo vị trí set/câu. Đã đưa lên web rồi thì chỉ THÊM vào cuối, không chèn/xóa/đổi thứ tự."""
import json, os

def mcq(n, q, options, answer, explain, tag, note=None):
    d = {"n": n, "q": q, "options": options, "answer": answer, "explain": explain, "tag": tag}
    if note: d["note"] = note
    return d

def fill(n, q, answer, explain, tag, show=None):
    d = {"type": "fill", "n": n, "q": q, "answer": answer if isinstance(answer, list) else [answer], "explain": explain, "tag": tag}
    if show: d["show"] = show
    return d

def write(n, q, answer, explain, tag):
    return {"type": "write", "n": n, "q": q, "answer": answer, "explain": explain, "tag": tag}

B = lambda s: f"<b>{s}</b>"
BL = "<span class='blank'>________</span>"

# =====================================================================
# LÍ THUYẾT
# =====================================================================
T1 = """
<h3 class="h3">1. Biến đổi câu: Quá khứ đơn ↔ Hiện tại hoàn thành</h3>
<table class="gt stack"><thead><tr><th>Dạng</th><th>Quá khứ đơn</th><th>Hiện tại hoàn thành</th></tr></thead><tbody>
<tr><td><b>Lần cuối làm gì</b></td><td>S + last + V2 + khoảng thời gian + ago<br>The last time + S + V2 + was + …</td><td>S + haven't/hasn't + V3 + for/since …<br>It is/has been + khoảng thời gian + since + S + (last) + V2</td></tr>
<tr><td><b>Bắt đầu làm gì</b></td><td>S + started/began + V-ing/to V + … ago / in …</td><td>S + have/has + V3 (hoặc been V-ing) + for/since …</td></tr>
<tr><td><b>Hỏi thời điểm bắt đầu</b></td><td>When did + S + start/begin + V-ing/to V?</td><td>How long have/has + S + V3 (hoặc been V-ing)?</td></tr>
</tbody></table>
<div class="hk-box"><b>Dạng “lần đầu tiên”</b> (hai vế đều dùng hiện tại hoàn thành):<br><b>This is the first time + S + have/has + V3</b><br>= <b>S + have/has + never + V3 + before</b></div>
<div class="hk-tip"><b>Lưu ý</b><ul>
<li><b>for</b> + khoảng thời gian (for two years); <b>since</b> + mốc thời gian (since 2020).</li>
<li>Không dùng <b>ago</b> với hiện tại hoàn thành.</li>
<li>Hành động đã kết thúc hẳn trong quá khứ thì dùng quá khứ đơn, dù câu có “for”: <i>She lived in Hue for five years. Now she lives in Da Nang.</i></li></ul></div>
<div class="hk-box"><b>Ví dụ biến đổi</b><ul>
<li><i>I last saw him two years ago.</i> → <i>I <b>haven't seen</b> him <b>for</b> two years.</i> → <i><b>It has been</b> two years <b>since</b> I last saw him.</i></li>
<li><i>She started learning English in 2019.</i> → <i>She <b>has learnt / has been learning</b> English <b>since</b> 2019.</i></li>
<li><i>When did you start playing chess?</i> → <i><b>How long have you played / been playing</b> chess?</i></li></ul></div>"""

T2 = """
<h3 class="h3">2. Must / have to và mustn't / don't have to</h3>
<p><b>a. Cách dùng</b></p>
<table class="gt stack"><thead><tr><th>Cấu trúc</th><th>Ý nghĩa</th><th>Ví dụ</th></tr></thead><tbody>
<tr><td><b>must + V</b></td><td>phải (thường do người nói thấy cần thiết)</td><td><i>I must call my mum tonight.</i></td></tr>
<tr><td><b>have/has to + V</b></td><td>phải (thường do quy định, hoàn cảnh)</td><td><i>We have to wear uniforms.</i></td></tr>
<tr><td><b>mustn't + V</b></td><td>không được phép (cấm)</td><td><i>You mustn't cheat in the exam.</i></td></tr>
<tr><td><b>don't/doesn't have to + V</b></td><td>không cần thiết (làm hay không đều được)</td><td><i>You don't have to come early.</i></td></tr>
</tbody></table>
<p><b>b. Dấu hiệu nhận biết</b></p>
<table class="gt stack"><thead><tr><th>Gặp từ / cụm từ</th><th>Nghĩa</th><th>Dùng</th></tr></thead><tbody>
<tr><td>necessary, essential</td><td>cần thiết</td><td><b>must / have to</b></td></tr>
<tr><td>compulsory, obligatory, mandatory</td><td>bắt buộc</td><td><b>must / have to</b></td></tr>
<tr><td>be required to, be obliged to</td><td>bị yêu cầu, có nghĩa vụ phải</td><td><b>must / have to</b></td></tr>
<tr><td>prohibited, forbidden, banned</td><td>bị cấm</td><td><b style="color:var(--bad)">mustn't</b></td></tr>
<tr><td>not allowed, not permitted</td><td>không được phép</td><td><b style="color:var(--bad)">mustn't</b></td></tr>
<tr><td>against the rules / the law, illegal</td><td>trái quy định, trái luật</td><td><b style="color:var(--bad)">mustn't</b></td></tr>
<tr><td>not necessary, unnecessary, no need</td><td>không cần thiết</td><td><b style="color:var(--ok)">don't/doesn't have to</b></td></tr>
<tr><td>optional, voluntary</td><td>không bắt buộc, tự nguyện</td><td><b style="color:var(--ok)">don't/doesn't have to</b></td></tr>
<tr><td>not compulsory, not required</td><td>không bắt buộc</td><td><b style="color:var(--ok)">don't/doesn't have to</b></td></tr>
</tbody></table>
<div class="hk-box"><b>Ví dụ</b><ul>
<li><i>Smoking is prohibited here.</i> → You <b>mustn't</b> smoke here.</li>
<li><i>It is compulsory to wear a helmet.</i> → You <b>have to</b> wear a helmet.</li>
<li><i>Joining the club is optional.</i> → You <b>don't have to</b> join the club.</li></ul></div>
<div class="hk-tip"><b>Lưu ý</b><ul>
<li><b>not allowed</b> (cấm → mustn't) khác <b>not required</b> (không bắt buộc → don't have to).</li>
<li>Quá khứ: must / have to → <b>had to</b>; don't have to → <b>didn't have to</b>; mustn't → <b>wasn't/weren't allowed to</b>.</li>
<li>Câu hỏi: <b>Do/Does + S + have to + V?</b> (Did … have to …? ở quá khứ).</li></ul></div>"""

T3 = """
<h3 class="h3">3. Động từ trạng thái (Stative verbs)</h3>
<p><b>a. Thường không chia tiếp diễn</b></p>
<p>know, understand, believe, like, love, hate, want, need, prefer, belong, own, seem, contain…</p>
<p><b>b. Động từ nối + TÍNH TỪ (không dùng trạng từ)</b></p>
<table class="gt stack"><thead><tr><th>Động từ</th><th>Nghĩa</th><th>Ví dụ</th></tr></thead><tbody>
<tr><td><b>sound</b></td><td>nghe có vẻ</td><td>Your idea sounds <b>great</b>.</td></tr>
<tr><td><b>look</b></td><td>trông có vẻ</td><td>She looks <b>tired</b>.</td></tr>
<tr><td><b>seem / appear</b></td><td>có vẻ, dường như</td><td>He seems <b>friendly</b>.</td></tr>
<tr><td><b>taste</b></td><td>có vị</td><td>The soup tastes <b>delicious</b>.</td></tr>
<tr><td><b>smell</b></td><td>có mùi</td><td>The flowers smell <b>sweet</b>.</td></tr>
<tr><td><b>feel</b></td><td>cảm thấy; sờ vào thấy</td><td>This scarf feels <b>soft</b>.</td></tr>
<tr><td><b>become / get / turn</b></td><td>trở nên</td><td>The leaves turn <b>yellow</b>.</td></tr>
<tr><td><b>stay / remain</b></td><td>vẫn, giữ nguyên</td><td>Please stay <b>calm</b>.</td></tr>
</tbody></table>
<div class="hk-box"><b>So sánh</b><ul>
<li>She looks <b>angry</b>. (Cô ấy trông có vẻ giận.) → <i>look</i> = trông có vẻ → tính từ.</li>
<li>She is looking <b>angrily</b> at him. (Cô ấy đang nhìn anh ta một cách giận dữ.) → <i>look at</i> = hành động nhìn → trạng từ.</li></ul></div>
<div class="hk-tip"><b>Mẹo: một động từ, hai nghĩa</b><ul>
<li><b>have</b>: sở hữu (stative) → <i>They have a car.</i> / ăn, uống, tổ chức (hành động) → <i>She is having a meeting.</i></li>
<li><b>think</b>: cho rằng (stative) → <i>I think it's good.</i> / cân nhắc (hành động) → <i>We are thinking of moving.</i></li>
<li><b>taste, smell, weigh, feel</b>: khi chỉ <i>hành động</i> nếm, ngửi, cân, sờ thì chia tiếp diễn được và đi với trạng từ: <i>Mum is smelling the milk. The doctor is weighing the baby.</i></li>
<li><b>be</b> + being + tính từ: cư xử như thế nào <i>trong lúc này</i> → <i>You are being very childish.</i></li></ul></div>"""

T4 = """
<h3 class="h3">4. Danh động từ (V-ing) làm chủ ngữ và tân ngữ</h3>
<ul>
<li><b>Chủ ngữ:</b> V-ing + … + <b>động từ số ít</b>. <i>Learning languages <b>takes</b> time.</i></li>
<li><b>Tân ngữ sau động từ:</b> enjoy, avoid, mind, finish, suggest, practise, consider, deny, admit, keep, give up…</li>
<li><b>Tân ngữ sau giới từ:</b> interested in, good at, fond of, apologise for, look forward to…</li>
<li><b>Phủ định:</b> not + V-ing. <i><b>Not getting</b> enough sleep is bad for you.</i></li></ul>
<table class="gt stack"><thead><tr><th>Động từ</th><th>+ V-ing</th><th>+ to V</th></tr></thead><tbody>
<tr><td><b>remember / forget</b></td><td>nhớ/quên việc <b>đã</b> làm</td><td>nhớ/quên việc <b>phải</b> làm</td></tr>
<tr><td><b>stop</b></td><td>dừng hẳn việc đang làm</td><td>dừng lại để làm việc khác</td></tr>
<tr><td><b>try</b></td><td>thử làm</td><td>cố gắng làm</td></tr>
</tbody></table>
<div class="hk-box"><b>Biến đổi câu:</b> It is + adj + to V → <b>V-ing … + is + adj</b><br><i>It is dangerous to swim here.</i> → <i><b>Swimming</b> here <b>is</b> dangerous.</i></div>
<div class="hk-tip"><b>Bẫy hay gặp</b><ul>
<li><b>look forward to</b>, <b>be used to</b>: “to” là giới từ → theo sau là <b>V-ing</b> (look forward to <b>meeting</b>).</li>
<li><b>decide, want, plan, hope, agree</b> + <b>to V</b> (không phải V-ing): <i>They decided <b>not to go</b>.</i></li>
<li><b>suggest + V-ing</b> (không dùng suggest to V): <i>Hoa suggested <b>going</b> to the museum.</i></li></ul></div>"""

T5 = """
<h3 class="h3">5. Mệnh đề phân từ hiện tại và quá khứ</h3>
<table class="gt stack"><thead><tr><th></th><th>Hiện tại phân từ (V-ing)</th><th>Quá khứ phân từ (V3/ed)</th></tr></thead><tbody>
<tr><td><b>Nghĩa</b></td><td>chủ động</td><td>bị động</td></tr>
<tr><td><b>Ví dụ</b></td><td><b>Feeling</b> tired, she went to bed.</td><td><b>Built</b> in 1900, the house is very old.</td></tr>
</tbody></table>
<div class="hk-box"><b>Các bước rút gọn</b><ol>
<li>Kiểm tra hai mệnh đề có <b>cùng chủ ngữ</b> không.</li>
<li>Bỏ liên từ (because, as, when, if…) và chủ ngữ của mệnh đề phụ. Có thể giữ <i>when, while, if</i>.</li>
<li>Chủ động → <b>V-ing</b>; bị động → <b>V3/ed</b> (bỏ be).</li>
<li>Phủ định: thêm <b>not</b> phía trước. <i>Not knowing the answer, he kept silent.</i></li></ol></div>
<div class="hk-tip"><b>Lỗi hay gặp: hai vế khác chủ ngữ</b><br>✗ <i>Walking home, the rain started.</i> (cơn mưa không thể đi bộ)<br>✓ <i>While I was walking home, the rain started.</i></div>
<div class="hk-box"><b>Cách chọn V-ing hay V3 thật nhanh</b>: tự hỏi “chủ ngữ của câu chính <b>tự làm</b> hành động đó hay <b>bị/được</b> tác động?”<ul>
<li><i>___ (surround) by mountains, the village…</i> → ngôi làng <b>được</b> bao quanh → <b>Surrounded</b>.</li>
<li><i>___ (realise) he had left his keys, Minh…</i> → Minh <b>tự</b> nhận ra → <b>Realising</b>.</li></ul></div>"""

theory = {"sets": [
    {"title": "1. QKĐ ↔ HTHT", "intro": T1},
    {"title": "2. Must / have to", "intro": T2},
    {"title": "3. Stative verbs", "intro": T3},
    {"title": "4. Gerunds", "intro": T4},
    {"title": "5. Participle clauses", "intro": T5},
]}
for _s in theory["sets"]:
    _s["pdf"] = "pdf/hk1-de-cuong.pdf"; _s["pdfLabel"] = "Tải đề cương PDF (in ra giấy)"

# =====================================================================
# BÀI 1 – QKĐ ↔ HTHT
# =====================================================================
TG1 = "QKĐ ↔ HTHT"
WR = "<p class='instr'>Rewrite the sentences, using the words in brackets. Do not change the meaning.</p><p>Gõ <b>cả câu hoàn chỉnh</b>. Bấm Nộp bài để so với đáp án mẫu và đọc giải thích.</p>"
b1 = [
 write(1, "The last time I visited Hoi An was three years ago. <b>(for)</b>",
  ["I haven't visited Hoi An for three years.", "I have not been to Hoi An for three years.", "I haven't been to Hoi An for three years."],
  "“The last time + S + V2 + was + khoảng thời gian + ago” → “S + haven't/hasn't + V3 + for + khoảng thời gian”. Bỏ “ago”, dùng “for three years”.", TG1),
 write(2, "My father started working for this company in 2015. <b>(since)</b>",
  ["My father has worked for this company since 2015.", "My father has been working for this company since 2015."],
  "“started + V-ing + in + mốc thời gian” → “have/has + V3 (hoặc has been V-ing) + since + mốc”. 2015 là mốc thời gian nên dùng since. Chủ ngữ “My father” số ít → has.", TG1),
 write(3, "Lan hasn't eaten fast food for two months. <b>(ago)</b>",
  ["Lan last ate fast food two months ago.", "The last time Lan ate fast food was two months ago."],
  "“S + hasn't + V3 + for + khoảng thời gian” → “S + last + V2 + khoảng thời gian + ago”. eat → ate. Lưu ý: “ago” chỉ đi với quá khứ đơn.", TG1),
 write(4, "My family have lived in Da Nang for ten years. <b>(started)</b>",
  ["My family started living in Da Nang ten years ago.", "My family started to live in Da Nang ten years ago."],
  "“have + V3 + for + khoảng thời gian” → “started + V-ing/to V + khoảng thời gian + ago”. Đổi “for ten years” thành “ten years ago”.", TG1),
 write(5, "This is the first time my grandmother has used a smartphone. <b>(never)</b>",
  ["My grandmother has never used a smartphone before."],
  "“This is the first time + S + has + V3” = “S + has + never + V3 + before”. Nhớ thêm “before” ở cuối câu.", TG1),
 write(6, "When did you begin learning to play the guitar? <b>(how long)</b>",
  ["How long have you been learning to play the guitar?", "How long have you learnt to play the guitar?", "How long have you learned to play the guitar?"],
  "“When did + S + begin + V-ing?” → “How long have/has + S + been V-ing / V3?”. Hành động vẫn đang tiếp diễn nên dạng “have been learning” là tự nhiên nhất.", TG1),
 write(7, "They last met each other six months ago. <b>(since)</b>",
  ["It has been six months since they last met each other.", "It is six months since they last met each other.", "It's six months since they last met each other.", "It has been six months since they last met.", "It is six months since they last met."],
  "“S + last + V2 + khoảng thời gian + ago” → “It is/has been + khoảng thời gian + since + S + last + V2”. Không viết “They haven't met each other since six months” vì sau since phải là mốc thời gian, không phải khoảng thời gian.", TG1),
 write(8, "It has been raining since six o'clock this morning. <b>(began)</b>",
  ["It began raining at six o'clock this morning.", "It began to rain at six o'clock this morning."],
  "“has been V-ing + since + mốc giờ” → “began + V-ing/to V + at + mốc giờ”. Với giờ cụ thể dùng giới từ “at” (at six o'clock).", TG1),
 write(9, "I haven't heard from Nam since August. <b>(last)</b>",
  ["I last heard from Nam in August.", "The last time I heard from Nam was in August."],
  "“haven't + V3 + since + mốc” → “S + last + V2 + in + mốc” (hear → heard). Tháng đi với giới từ “in”.", TG1),
 write(10, "Mai has never tried Thai food before. <b>(first)</b>",
  ["This is the first time Mai has tried Thai food.", "It is the first time Mai has tried Thai food.", "It's the first time Mai has tried Thai food."],
  "“S + has never + V3 + before” → “This is the first time + S + has + V3”. Vế sau vẫn dùng hiện tại hoàn thành (has tried), bỏ “never” và “before”.", TG1),
 write(11, "Our teacher hasn't given us a test for three weeks. <b>(ago)</b>",
  ["Our teacher last gave us a test three weeks ago.", "The last time our teacher gave us a test was three weeks ago."],
  "“hasn't + V3 + for + khoảng thời gian” → “last + V2 + khoảng thời gian + ago” (give → gave).", TG1),
 write(12, "She started writing the novel two years ago, and she is still writing it. <b>(been)</b>",
  ["She has been writing the novel for two years."],
  "Hành động bắt đầu trong quá khứ và vẫn đang tiếp diễn (“is still writing”) → hiện tại hoàn thành tiếp diễn: “has been + V-ing + for + khoảng thời gian”.", TG1),
]

# =====================================================================
# BÀI 2 – MUST / HAVE TO
# =====================================================================
TG2 = "Must / have to"
b2a = [
 fill(1, f"Put your phone away, please. You {BL} use it during the exam. If the teacher sees it, you will get zero.",
  ["mustn't", "must not"], "Dùng điện thoại trong giờ thi là <b>bị cấm</b> (dùng sẽ bị 0 điểm) → <b>mustn't</b>. Không dùng “don't have to” vì nghĩa đó là “không cần”, không phải “cấm”.", TG2, "mustn't"),
 fill(2, f"Tomorrow is Sunday and I have no plans, so I {BL} get up early. I can stay in bed until nine.",
  ["don't have to", "do not have to"], "“I can stay in bed until nine” → dậy sớm là <b>không cần thiết</b> → <b>don't have to</b>. “mustn't” sai vì không ai cấm dậy sớm.", TG2, "don't have to"),
 fill(3, f"My brother has just moved to an international school. Students there {BL} wear a uniform, so he often goes to school in jeans and a T-shirt.",
  ["don't have to", "do not have to"], "Bạn ấy mặc quần jean đi học → mặc đồng phục là <b>không bắt buộc</b> → <b>don't have to</b>. Chủ ngữ “Students” số nhiều nên dùng don't (không phải doesn't).", TG2, "don't have to"),
 fill(4, f"I haven't spoken to my grandparents for two weeks, and I really miss them. I {BL} call them tonight.",
  ["must"], "Đây là cảm nhận, mong muốn <b>của chính người nói</b> (“I really miss them”), không phải quy định → <b>must</b>.", TG2, "must"),
 fill(5, f"We missed the last bus after the concert yesterday, and there were no taxis around. In the end, we {BL} walk home in the rain.",
  ["had to"], "Có “yesterday” → quá khứ. Hoàn cảnh bắt buộc (hết xe buýt, không có taxi) → <b>had to</b>. “must” không có dạng quá khứ.", TG2, "had to"),
 fill(6, f"I'd love to come to your party, but I can't. Our teacher wants the project by tomorrow morning, so I {BL} finish it tonight.",
  ["have to"], "Nghĩa vụ đến từ <b>yêu cầu của giáo viên</b> (bên ngoài) → <b>have to</b>. Chủ ngữ “I” → have to (không phải has to).", TG2, "have to"),
 fill(7, f"The monkeys in this park may look hungry, but visitors {BL} feed them. Human food can make them seriously ill.",
  ["mustn't", "must not"], "Cho khỉ ăn có thể làm chúng ốm nặng → hành động <b>bị cấm</b> → <b>mustn't</b>.", TG2, "mustn't"),
 fill(8, f"Your sister always leaves the club early. {BL} she {BL} take care of the baby every afternoon? <br><span class='meta'>(Điền 2 chỗ trống, cách nhau bằng dấu /. Ví dụ: Do / have to)</span>",
  ["does/have to", "does / have to", "does - have to", "does, have to", "does have to", "does she have to"], "Câu hỏi với have to: <b>Do/Does + S + have to + V?</b> Chủ ngữ “she” → <b>Does … have to</b>. Không dùng “Must she…” vì câu hỏi về việc phải làm do hoàn cảnh (chăm em bé mỗi chiều). Sau “Does” động từ trở về nguyên mẫu “have”, không phải “has”.", TG2, "Does / have to"),
 fill(9, f"Entry to the museum was free for students last week, so Mai {BL} pay for her ticket. She spent the money on a book instead.",
  ["didn't have to", "did not have to"], "Có “last week” → quá khứ. Vé miễn phí → <b>không cần</b> trả tiền → <b>didn't have to</b>.", TG2, "didn't have to"),
]
b2b = [
 write(10, "Lunch is provided on the trip, so it isn't necessary for us to bring our own food.<br>→ Lunch is provided on the trip, so we …",
  ["Lunch is provided on the trip, so we don't have to bring our own food."],
  "“it isn't necessary” (không cần thiết) → don't have to. Gõ lại cả câu: Lunch is provided on the trip, so we don't have to bring our own food.", TG2),
 write(11, "Swimming in this part of the river is prohibited because the water is very deep.<br>→ You …",
  ["You mustn't swim in this part of the river because the water is very deep.", "You mustn't swim in this part of the river.", "You are not allowed to swim in this part of the river because the water is very deep."],
  "“prohibited” (bị cấm) → mustn't + V nguyên mẫu (swim).", TG2),
 write(12, "According to the school rules, it is compulsory for students to wear helmets when they ride electric bikes.<br>→ According to the school rules, students …",
  ["According to the school rules, students have to wear helmets when they ride electric bikes.", "According to the school rules, students must wear helmets when they ride electric bikes."],
  "“compulsory” (bắt buộc) do quy định của trường → have to (must cũng được chấp nhận). Chủ ngữ “students” số nhiều → have to.", TG2),
 write(13, "Joining the summer camp is optional, so students can stay at home if they want.<br>→ Students …",
  ["Students don't have to join the summer camp.", "Students don't have to join the summer camp, so they can stay at home if they want.", "Students don't have to join the summer camp. They can stay at home if they want."],
  "“optional” (không bắt buộc) → don't have to. Students don't have to join the summer camp (they can stay at home if they want).", TG2),
]

# =====================================================================
# BÀI 3 – STATIVE VERBS
# =====================================================================
TG3 = "Stative verbs"
b3 = [
 mcq(1, f"Please don't disturb Ms Lan. She {BL} a meeting with some parents in her office.",
  ["is having", "has", "have", "had"], 0,
  ["“have a meeting” = tổ chức/tham dự cuộc họp, là <b>hành động</b> nên chia tiếp diễn được; “Please don't disturb” cho thấy việc đang diễn ra lúc nói.",
   "hiện tại đơn, chỉ thói quen/sự thật, không hợp với tình huống “đang họp nên đừng làm phiền”.",
   "sai chia động từ: chủ ngữ “She” số ít không đi với “have”.",
   "quá khứ đơn, không hợp vì cô Lan đang họp ngay lúc này."], TG3),
 mcq(2, f"Although the chef followed the recipe exactly, the soup still tasted {BL}, so he added some lemon juice.",
  ["strangely", "strangeness", "strange", "strangers"], 2,
  ["trạng từ; sau động từ nối “taste” (có vị) phải dùng tính từ.",
   "danh từ (sự kì lạ), không đứng sau “tasted” để miêu tả vị.",
   "tính từ “lạ”. “taste + adj” = có vị như thế nào → “tasted strange” (có vị lạ).",
   "danh từ số nhiều (người lạ), không hợp nghĩa."], TG3),
 mcq(3, f"“How about volunteering at the animal shelter this weekend?” – “That {BL} great! What time should we meet?”",
  ["is sounding", "sounds", "sound", "has been sounding"], 1,
  ["“sound” (nghe có vẻ) là động từ trạng thái, không chia tiếp diễn.",
   "hiện tại đơn, chủ ngữ “That” số ít → sounds. “That sounds great!” = Nghe hay đấy!",
   "thiếu “-s” với chủ ngữ số ít “That”.",
   "hiện tại hoàn thành tiếp diễn, không dùng với động từ trạng thái và không hợp ngữ cảnh."], TG3),
 mcq(4, f"The police officer looked {BL} at the driver's licence before giving it back to him.",
  ["careful", "care", "careless", "carefully"], 3,
  ["tính từ; nhưng ở đây “look at” là hành động <b>nhìn</b>, cần trạng từ bổ nghĩa.",
   "danh từ/động từ (sự cẩn thận/quan tâm), sai từ loại.",
   "tính từ “bất cẩn”, vừa sai từ loại vừa sai nghĩa.",
   "trạng từ “một cách cẩn thận”, bổ nghĩa cho hành động “looked at” (nhìn chăm chú)."], TG3,
  "Phân biệt: <i>He looks careful</i> (trông có vẻ cẩn thận – look là động từ nối) với <i>He looked carefully at…</i> (nhìn một cách cẩn thận – hành động)."),
 mcq(5, f"At the moment, we {BL} of moving to a bigger house because our flat is too small for five people.",
  ["think", "are thinking", "thinks", "thought"], 1,
  ["“think” chỉ ý kiến thì không chia tiếp diễn, nhưng “think of + V-ing” = cân nhắc, là hành động; “At the moment” cần thì tiếp diễn.",
   "“think of + V-ing” (đang cân nhắc việc gì) là hành động đang diễn ra; có “At the moment” → hiện tại tiếp diễn.",
   "sai chủ ngữ: “we” không đi với “thinks”.",
   "quá khứ đơn, không hợp với “At the moment”."], TG3),
 mcq(6, f"This suitcase {BL} more than 23 kilos, so you will have to pay an extra fee at the airport.",
  ["weighs", "is weighing", "weigh", "weighing"], 0,
  ["“weigh” = nặng (bao nhiêu), chỉ trạng thái → hiện tại đơn, chủ ngữ số ít → weighs.",
   "“is weighing” chỉ hành động <b>cân</b> một vật; chiếc vali không thể tự cân.",
   "thiếu “-s” với chủ ngữ số ít “This suitcase”.",
   "V-ing đứng một mình không làm động từ chính được."], TG3),
 mcq(7, f"When Nam heard that he had won the scholarship, he looked extremely {BL}.",
  ["happily", "happiness", "happy", "happier"], 2,
  ["trạng từ; “look” ở đây là động từ nối (trông có vẻ) nên cần tính từ.",
   "danh từ (niềm hạnh phúc), không đứng sau “extremely”.",
   "tính từ; “look + adj” = trông có vẻ → “looked extremely happy”.",
   "so sánh hơn, nhưng câu không có đối tượng so sánh và “extremely” không đi với so sánh hơn."], TG3),
 mcq(8, f"The little girl tasted the medicine {BL} because she was afraid that it would be bitter.",
  ["nervous", "nervously", "nerve", "nervousness"], 1,
  ["tính từ; “tasted the medicine” là hành động <b>nếm</b> (có tân ngữ), cần trạng từ.",
   "trạng từ “một cách lo lắng”, bổ nghĩa cho hành động nếm thuốc.",
   "danh từ (dây thần kinh/sự can đảm), sai từ loại.",
   "danh từ (sự lo lắng), sai từ loại."], TG3,
  "“taste + tân ngữ” = nếm (hành động) → trạng từ. “taste + tính từ” = có vị (trạng thái)."),
 mcq(9, f"Look! Mum {BL} the milk to check whether it has gone bad.",
  ["smells", "smell", "smelt", "is smelling"], 3,
  ["hiện tại đơn; nhưng “Look!” báo hiệu việc đang diễn ra ngay lúc nói.",
   "sai chủ ngữ: “Mum” số ít, và không hợp thì.",
   "quá khứ đơn, mâu thuẫn với “Look!”.",
   "“smell + tân ngữ” = ngửi, là hành động nên chia tiếp diễn được; “Look!” → hiện tại tiếp diễn."], TG3),
 mcq(10, f"Your voice sounds {BL} today. Have you caught a cold?",
  ["different", "differently", "difference", "differ"], 0,
  ["tính từ; “sound + adj” = nghe có vẻ → giọng nghe khác.",
   "trạng từ, không đứng sau động từ nối “sound”.",
   "danh từ (sự khác biệt), sai từ loại.",
   "động từ (khác nhau), không đứng sau “sounds”."], TG3),
 mcq(11, f"The new student seems {BL}, but in fact, he is very friendly once you get to know him.",
  ["shyly", "shyness", "shy", "shying"], 2,
  ["trạng từ, không đứng sau động từ nối “seem”.",
   "danh từ (sự nhút nhát), sai từ loại.",
   "tính từ; “seem + adj” = có vẻ → “seems shy” (có vẻ nhút nhát).",
   "V-ing của “shy” (động từ: giật mình lùi lại), không hợp nghĩa."], TG3),
 mcq(12, f"I can't talk right now. The doctor {BL} my little brother to see if he has put on any weight.",
  ["weighs", "weigh", "weighed", "is weighing"], 3,
  ["hiện tại đơn; nhưng “right now” cho thấy hành động đang diễn ra.",
   "sai chủ ngữ “The doctor” số ít và sai thì.",
   "quá khứ đơn, mâu thuẫn với “right now”.",
   "“weigh + tân ngữ” = cân (hành động) → chia tiếp diễn được; “right now” → is weighing."], TG3),
 mcq(13, f"My grandparents {BL} a small coffee shop near the beach, and they open it at six every morning.",
  ["are having", "have", "has", "are owning"], 1,
  ["“have” nghĩa là sở hữu thì không chia tiếp diễn.",
   "“have” = sở hữu (trạng thái) → hiện tại đơn, chủ ngữ số nhiều → have.",
   "sai chủ ngữ: “My grandparents” số nhiều.",
   "“own” (sở hữu) là động từ trạng thái, không chia tiếp diễn."], TG3),
 mcq(14, f"“What's your opinion of the new timetable?” – “I {BL} it gives us more time to relax.”",
  ["am thinking", "thinks", "think", "have been thinking"], 2,
  ["“think” = cho rằng (nêu ý kiến) là trạng thái, không chia tiếp diễn.",
   "sai chủ ngữ “I”.",
   "“I think…” = Tôi nghĩ rằng (ý kiến) → hiện tại đơn.",
   "hiện tại hoàn thành tiếp diễn chỉ quá trình suy nghĩ kéo dài, không dùng để nêu ý kiến."], TG3),
 mcq(15, f"The cake in the oven smells {BL}, but we have to wait another ten minutes before we can eat it.",
  ["wonderful", "wonderfully", "wonder", "wonders"], 0,
  ["tính từ; “smell + adj” = có mùi → “smells wonderful” (thơm tuyệt).",
   "trạng từ, không đứng sau động từ nối “smell”.",
   "danh từ/động từ (kì quan; tự hỏi), sai từ loại.",
   "danh từ số nhiều/động từ chia số ít, sai từ loại."], TG3),
 mcq(16, f"Stop it, Huy! You {BL} very childish, and everybody is looking at you.",
  ["be", "is being", "has been", "are being"], 3,
  ["“be” nguyên mẫu không làm động từ chính sau “You”.",
   "sai chủ ngữ: “You” đi với “are”.",
   "sai chủ ngữ (You → have been) và không nhấn mạnh hành vi ngay lúc này.",
   "“be being + adj” = đang cư xử như thế nào ngay lúc này (tạm thời); “You” → are being."], TG3),
]

# =====================================================================
# BÀI 4 – GERUNDS
# =====================================================================
TG4 = "Gerunds"
b4a = [
 fill(1, f"{BL} <b>(read)</b> books before bed helps me relax.", ["Reading"], "V-ing làm <b>chủ ngữ</b> → <b>Reading</b> books… (động từ chính “helps” chia số ít).", TG4),
 fill(2, f"My sister enjoys {BL} <b>(cook)</b> for the family.", ["cooking"], "<b>enjoy + V-ing</b> → cooking.", TG4),
 fill(3, f"Would you mind {BL} <b>(open)</b> the window?", ["opening"], "<b>mind + V-ing</b> → Would you mind opening…? (Bạn có phiền mở… không?)", TG4),
 fill(4, f"They decided {BL} <b>(not/go)</b> camping because of the rain.", ["not to go"], "Bẫy! <b>decide + to V</b>, phủ định là <b>not to V</b> → decided not to go. Không dùng “not going”.", TG4),
 fill(5, f"He is interested in {BL} <b>(learn)</b> about ASEAN cultures.", ["learning"], "Sau <b>giới từ</b> (in) dùng V-ing → interested in learning.", TG4),
 fill(6, f"I look forward to {BL} <b>(meet)</b> you soon.", ["meeting"], "<b>look forward to + V-ing</b> (“to” là giới từ) → meeting.", TG4),
 fill(7, f"{BL} <b>(not/get)</b> enough sleep is bad for your health.", ["Not getting"], "V-ing làm chủ ngữ, phủ định: <b>not + V-ing</b> → Not getting.", TG4),
 fill(8, f"Remember {BL} <b>(lock)</b> the door when you leave.", ["to lock"], "<b>remember + to V</b> = nhớ <b>phải</b> làm (việc chưa làm: khi em rời đi) → to lock.", TG4),
 fill(9, f"I remember {BL} <b>(visit)</b> this museum when I was six.", ["visiting"], "<b>remember + V-ing</b> = nhớ <b>đã</b> làm (việc trong quá khứ: when I was six) → visiting.", TG4),
 fill(10, f"Learning new languages {BL} <b>(take)</b> time.", ["takes"], "Chủ ngữ là V-ing (Learning new languages) → động từ chia <b>số ít</b>: takes. Đừng nhầm với “languages” số nhiều.", TG4),
]
b4b = [
 write(11, "It is dangerous to swim alone in this river, especially after heavy rain.<br>→ Swimming …",
  ["Swimming alone in this river is dangerous, especially after heavy rain."],
  "It is + adj + to V → V-ing … + is + adj: Swimming alone in this river is dangerous, especially after heavy rain.", TG4),
 write(12, "“Why don't we go to the museum instead of staying at home all weekend?” said Hoa.<br>→ Hoa suggested …",
  ["Hoa suggested going to the museum instead of staying at home all weekend."],
  "“Why don't we + V?” = lời gợi ý → suggest + V-ing: Hoa suggested going to the museum instead of staying at home all weekend.", TG4),
 write(13, "Although he is only twelve, my brother can cook traditional Vietnamese dishes very well.<br>→ Although he is only twelve, my brother is good …",
  ["Although he is only twelve, my brother is good at cooking traditional Vietnamese dishes."],
  "can + V + very well → be good at + V-ing (sau giới từ “at” dùng V-ing).", TG4),
 write(14, "“I'm sorry I broke your favourite cup while I was washing the dishes,” Phong said to his mother.<br>→ Phong apologised …",
  ["Phong apologised to his mother for breaking her favourite cup while he was washing the dishes.", "Phong apologised to his mother for breaking her favourite cup while washing the dishes.", "Phong apologised for breaking his mother's favourite cup while he was washing the dishes.", "Phong apologised for breaking his mother's favourite cup while washing the dishes.", "Phong apologized to his mother for breaking her favourite cup while he was washing the dishes.", "Phong apologised to his mother for having broken her favourite cup while he was washing the dishes."],
  "apologise (to sb) for + V-ing. Đổi “your” → “her” (chiếc cốc của mẹ) và “I” → “he”.", TG4),
 write(15, "It takes a lot of time and patience to learn a new language.<br>→ Learning …",
  ["Learning a new language takes a lot of time and patience."],
  "It takes + thời gian/công sức + to V → V-ing + takes + …: Learning a new language takes a lot of time and patience.", TG4),
 write(16, "If you spend too much time on social media, your eyesight may get worse.<br>→ Spending …",
  ["Spending too much time on social media may make your eyesight worse.", "Spending too much time on social media can make your eyesight worse.", "Spending too much time on social media may damage your eyesight.", "Spending too much time on social media may harm your eyesight."],
  "V-ing làm chủ ngữ: Spending too much time on social media may make your eyesight worse (make + O + adj).", TG4),
 write(17, "Nam no longer plays computer games because he wants to focus on his studies.<br>→ Nam has given up …",
  ["Nam has given up playing computer games because he wants to focus on his studies.", "Nam has given up playing computer games to focus on his studies."],
  "no longer + V = give up + V-ing (từ bỏ): Nam has given up playing computer games…", TG4),
 write(18, "I really want to meet my pen friend from Thailand when she visits Da Nang next month.<br>→ I'm looking forward …",
  ["I'm looking forward to meeting my pen friend from Thailand when she visits Da Nang next month."],
  "look forward to + V-ing (mong chờ): I'm looking forward to meeting my pen friend…", TG4),
]

# =====================================================================
# BÀI 5 – PARTICIPLE CLAUSES
# =====================================================================
TG5 = "Participle clauses"
b5a = [
 write(1, "Because she felt exhausted after the long journey, Mai went to bed without having dinner.",
  ["Feeling exhausted after the long journey, Mai went to bed without having dinner."],
  "Cùng chủ ngữ (she = Mai), nghĩa chủ động → bỏ “Because she”, felt → Feeling.", TG5),
 write(2, "The forest was badly damaged by the fire in 2019, so it took many years to recover.",
  ["Badly damaged by the fire in 2019, the forest took many years to recover."],
  "Cùng chủ ngữ (the forest), nghĩa bị động (was damaged) → bỏ “was”, dùng V3: Badly damaged…, the forest took many years to recover.", TG5),
 write(3, "While he was walking home from school yesterday, Nam came across an old friend he hadn't seen for years.",
  ["Walking home from school yesterday, Nam came across an old friend he hadn't seen for years.", "While walking home from school yesterday, Nam came across an old friend he hadn't seen for years."],
  "Cùng chủ ngữ (he = Nam), chủ động → Walking home… (có thể giữ “While”: While walking home…).", TG5),
 write(4, "If it is recycled properly, paper can be used again several times, which helps save trees.",
  ["Recycled properly, paper can be used again several times, which helps save trees.", "If recycled properly, paper can be used again several times, which helps save trees."],
  "Cùng chủ ngữ (it = paper), bị động (is recycled) → Recycled properly, paper… (có thể giữ “If”).", TG5),
 write(5, "As we didn't know the way to the station, we had to ask a police officer for directions.",
  ["Not knowing the way to the station, we had to ask a police officer for directions."],
  "Cùng chủ ngữ (we), chủ động, phủ định → Not + V-ing: Not knowing the way to the station, we…", TG5),
 write(6, "Because the house was built of wood more than a century ago, it caught fire easily during the dry season.",
  ["Built of wood more than a century ago, the house caught fire easily during the dry season."],
  "Cùng chủ ngữ (the house), bị động (was built) → Built of wood…, the house caught fire… Nhớ đưa “the house” lên làm chủ ngữ câu chính thay cho “it”.", TG5),
 write(7, "Linh opened the window of her hotel room and looked out at the fishing boats on the sea.",
  ["Opening the window of her hotel room, Linh looked out at the fishing boats on the sea.", "Having opened the window of her hotel room, Linh looked out at the fishing boats on the sea."],
  "Hai hành động liên tiếp của cùng một người → hành động trước rút thành V-ing: Opening the window…, Linh looked out…", TG5),
 write(8, "The students were encouraged by their form teacher, so they decided to join the campaign to clean up the beach.",
  ["Encouraged by their form teacher, the students decided to join the campaign to clean up the beach."],
  "Cùng chủ ngữ (the students), bị động (were encouraged) → Encouraged by their form teacher, the students decided…", TG5),
]
b5b = [
 fill(9, f"{BL} <b>(burn)</b> huge amounts of fossil fuels every day, factories release a lot of CO<sub>2</sub> into the atmosphere.", ["Burning"], "Các nhà máy <b>tự</b> đốt nhiên liệu → chủ động → <b>Burning</b>.", TG5),
 fill(10, f"{BL} <b>(surround)</b> by high mountains and thick forests, the village attracts visitors who want a peaceful holiday.", ["Surrounded"], "Ngôi làng <b>được</b> bao quanh (có “by”) → bị động → <b>Surrounded</b>.", TG5),
 fill(11, f"{BL} <b>(realise)</b> that he had left his keys at home, Minh phoned his mother for help.", ["Realising", "Realizing"], "Minh <b>tự</b> nhận ra → chủ động → <b>Realising</b> (Realizing).", TG5),
 fill(12, f"{BL} <b>(write)</b> in simple English, the book is suitable for beginners.", ["Written"], "Cuốn sách <b>được</b> viết → bị động → V3 của write là <b>Written</b>.", TG5),
 fill(13, f"{BL} <b>(not/know)</b> what to say, Hoa just smiled and nodded.", ["Not knowing"], "Hoa <b>không biết</b> (chủ động, phủ định) → <b>Not knowing</b>.", TG5),
 fill(14, f"{BL} <b>(establish)</b> in 1967, ASEAN helps its members work together for peace and development in the region.", ["Established"], "ASEAN <b>được</b> thành lập năm 1967 → bị động → <b>Established</b>.", TG5),
 fill(15, f"{BL} <b>(live)</b> far from the city centre, my grandparents rarely go to the cinema.", ["Living"], "Ông bà <b>sống</b> xa trung tâm (chủ động, nêu lí do) → <b>Living</b>.", TG5),
 fill(16, f"{BL} <b>(give)</b> clear instructions before the test, the students had no trouble completing it.", ["Given"], "Học sinh <b>được</b> giao hướng dẫn (bị động) → <b>Given</b>. Nếu là “Giving” thì học sinh là người đưa hướng dẫn – sai nghĩa.", TG5),
 fill(17, f"{BL} <b>(use)</b> carelessly, a gas cooker can cause a serious fire.", ["Used"], "Bếp ga <b>bị</b> sử dụng bất cẩn → bị động → <b>Used</b> (= If it is used carelessly).", TG5),
 fill(18, f"{BL} <b>(hope)</b> to keep fit, my father cycles to work every morning.", ["Hoping"], "Bố <b>hi vọng</b> (chủ động) → <b>Hoping</b>.", TG5),
 fill(19, f"{BL} <b>(not/tell)</b> about the change of plan, Nam waited at the school gate for an hour.", ["Not told", "Not being told", "Not having been told"], "Nam <b>không được</b> báo (bị động, phủ định) → <b>Not told</b>.", TG5, "Not told"),
 fill(20, f"The old man sat by the window, {BL} <b>(watch)</b> the children play in the yard.", ["watching"], "Hai hành động xảy ra cùng lúc, ông cụ <b>tự</b> ngắm (chủ động) → <b>watching</b>.", TG5),
]
b5c = [
 mcq(21, f"{BL} by the noise from the street, the baby started to cry.", ["Waking", "Woken", "Woke", "To wake"], 1,
  ["V-ing mang nghĩa chủ động (em bé đánh thức ai đó), sai nghĩa.",
   "V3 của wake, nghĩa bị động: em bé <b>bị</b> tiếng ồn đánh thức (có “by the noise”).",
   "quá khứ đơn, không dùng để mở đầu mệnh đề rút gọn.",
   "to V chỉ mục đích (để đánh thức), không hợp nghĩa."], TG5),
 mcq(22, f"{BL} the heavy traffic on the main road, Dad took a quieter route home.", ["Seen", "Saw", "Seeing", "To be seen"], 2,
  ["V3 – bị động (bố bị nhìn thấy), sai nghĩa.",
   "quá khứ đơn, không dùng làm mệnh đề rút gọn.",
   "V-ing – chủ động: bố <b>nhìn thấy</b> kẹt xe nên đi đường khác.",
   "to V bị động, sai nghĩa và sai cấu trúc."], TG5),
 mcq(23, f"{BL} in the mountains, the small village is covered in fog most mornings.", ["Locating", "Located", "Locates", "To locate"], 1,
  ["V-ing – chủ động (ngôi làng đi định vị cái gì), sai nghĩa.",
   "“be located in” = nằm ở → rút gọn bị động: Located in the mountains.",
   "động từ chia, không làm mệnh đề rút gọn.",
   "to V chỉ mục đích, không hợp nghĩa."], TG5),
 mcq(24, f"{BL} enough money for a taxi, we walked all the way back to the hotel.", ["Not have", "Not had", "Didn't have", "Not having"], 3,
  ["động từ nguyên mẫu, sai cấu trúc.",
   "V3 – bị động, sai nghĩa.",
   "động từ chia có trợ động từ, không làm mệnh đề rút gọn.",
   "phủ định của mệnh đề phân từ chủ động: <b>Not + V-ing</b> → Not having (= As we didn't have)."], TG5),
 mcq(25, f"{BL} regularly, an electric bike can last for more than ten years.", ["Checked", "Checking", "Checks", "Is checked"], 0,
  ["V3 – bị động: xe điện <b>được</b> kiểm tra thường xuyên (= If it is checked regularly).",
   "V-ing – chủ động (xe tự kiểm tra), sai nghĩa.",
   "động từ chia, sai cấu trúc.",
   "thiếu chủ ngữ, không làm mệnh đề rút gọn."], TG5),
 mcq(26, f"My grandmother sat in the garden, {BL} stories about her childhood to the children.", ["was told", "tells", "telling", "is telling"], 2,
  ["bị động và là động từ chia, sai.",
   "động từ chia, không nối trực tiếp sau dấu phẩy khi không có liên từ.",
   "V-ing – hành động xảy ra cùng lúc, bà <b>kể</b> chuyện (chủ động).",
   "hiện tại tiếp diễn, sai thì và sai cấu trúc."], TG5),
 mcq(27, f"{BL} by millions of tourists every year, Ha Long Bay needs better protection from plastic waste.", ["Visiting", "To visit", "Visits", "Visited"], 3,
  ["V-ing – chủ động (vịnh đi thăm…), sai nghĩa.",
   "to V chỉ mục đích, không hợp.",
   "động từ chia, sai cấu trúc.",
   "V3 – bị động: vịnh Hạ Long <b>được</b> du khách tham quan (có “by”)."], TG5),
 mcq(28, f"{BL} that the last bus had already left, the two friends decided to share a taxi.", ["Discovering", "Discover", "Discovered", "Being discovered"], 0,
  ["V-ing – chủ động: hai người bạn <b>phát hiện</b> chuyến xe cuối đã đi.",
   "nguyên mẫu, sai cấu trúc.",
   "V3 – bị động (hai người bạn bị phát hiện), sai nghĩa.",
   "bị động tiếp diễn, sai nghĩa."], TG5),
]
b5d = [
 mcq(29, "Because Lan was worried about her exam results, she couldn't sleep.",
  ["Worrying by her exam results, Lan couldn't sleep.", "Worried about her exam results, Lan couldn't sleep.", "Worried about her exam results, sleep was impossible for Lan.", "Was worried about her exam results, Lan couldn't sleep."], 1,
  ["“Worrying by” sai: “be worried about” rút gọn thành “Worried about”, không dùng V-ing với “by”.",
   "Đúng: cùng chủ ngữ Lan, “was worried” → Worried about…",
   "Sai chủ ngữ: chủ ngữ câu chính là “sleep”, mà giấc ngủ không thể lo lắng.",
   "Giữ “Was” là sai; mệnh đề rút gọn phải bỏ “be”."], TG5),
 mcq(30, "While we were walking along the beach, we saw a lot of plastic bottles.",
  ["Walked along the beach, we saw a lot of plastic bottles.", "Walking along the beach, a lot of plastic bottles were seen.", "Walk along the beach, we saw a lot of plastic bottles.", "Walking along the beach, we saw a lot of plastic bottles."], 3,
  ["“Walked” là V3 – bị động, sai nghĩa (chúng ta tự đi bộ).",
   "Sai chủ ngữ: chai nhựa không thể đi bộ.",
   "“Walk” nguyên mẫu, sai cấu trúc.",
   "Đúng: cùng chủ ngữ “we”, chủ động → Walking along the beach, we saw…"], TG5),
 mcq(31, "As the bridge was built more than a hundred years ago, it needs repairing.",
  ["Built more than a hundred years ago, the bridge needs repairing.", "Building more than a hundred years ago, the bridge needs repairing.", "Built more than a hundred years ago, people need to repair the bridge.", "Was built more than a hundred years ago, the bridge needs repairing."], 0,
  ["Đúng: cây cầu được xây (bị động) → Built…, the bridge needs repairing.",
   "“Building” – chủ động (cây cầu đi xây cái gì), sai nghĩa.",
   "Sai chủ ngữ: “people” không được xây cách đây 100 năm.",
   "Giữ “Was” là sai cấu trúc rút gọn."], TG5),
 mcq(32, "Since Phong didn't understand the question, he asked the teacher to explain it again.",
  ["Not understood the question, Phong asked the teacher to explain it again.", "Didn't understand the question, Phong asked the teacher to explain it again.", "Not understanding the question, Phong asked the teacher to explain it again.", "Not understanding the question, the teacher was asked to explain it again."], 2,
  ["“understood” là V3 – bị động, sai nghĩa (Phong tự không hiểu).",
   "Giữ trợ động từ “Didn't” là sai cấu trúc.",
   "Đúng: chủ động, phủ định → Not understanding…, Phong asked…",
   "Sai chủ ngữ: thầy cô không phải người không hiểu câu hỏi."], TG5),
 mcq(33, "If vegetables are stored in a cool place, they stay fresh for longer.",
  ["Storing in a cool place, vegetables stay fresh for longer.", "Stored in a cool place, vegetables stay fresh for longer.", "Stored in a cool place, we can keep vegetables fresh for longer.", "Are stored in a cool place, vegetables stay fresh for longer."], 1,
  ["“Storing” – chủ động (rau tự bảo quản cái gì), sai nghĩa.",
   "Đúng: rau được bảo quản (bị động) → Stored…, vegetables stay fresh…",
   "Sai chủ ngữ: “we” không được bảo quản ở nơi mát.",
   "Giữ “Are” là sai cấu trúc rút gọn."], TG5),
 mcq(34, "The boy heard a strange noise outside, so he turned on all the lights.",
  ["Heard a strange noise outside, the boy turned on all the lights.", "Hearing a strange noise outside, all the lights were turned on.", "Being heard a strange noise outside, the boy turned on all the lights.", "Hearing a strange noise outside, the boy turned on all the lights."], 3,
  ["“Heard” – V3 bị động, sai nghĩa (cậu bé tự nghe).",
   "Sai chủ ngữ: đèn không thể nghe thấy tiếng động.",
   "“Being heard” – bị động, sai nghĩa và sai ngữ pháp vì còn tân ngữ “a strange noise”.",
   "Đúng: cùng chủ ngữ “the boy”, chủ động → Hearing…, the boy turned on…"], TG5),
 mcq(35, "Which of the following sentences is <b>correct</b>?",
  ["Cooking dinner, the phone rang loudly.", "Cooked dinner, Mum heard the phone ring.", "Cooking dinner, Mum heard the phone ring.", "Cooking dinner, the phone was answered by Mum."], 2,
  ["Sai chủ ngữ: điện thoại không thể nấu bữa tối.",
   "“Cooked” – bị động, sai nghĩa (mẹ tự nấu).",
   "Đúng: mẹ đang nấu ăn (chủ động) thì nghe điện thoại reo.",
   "Sai chủ ngữ: chủ ngữ câu chính là “the phone”, không phải người nấu ăn."], TG5),
 mcq(36, "Which of the following sentences is <b>NOT correct</b>?",
  ["Looking out of the window, the rain was falling heavily.", "Surrounded by reporters, the singer refused to answer any questions.", "Painted in bright colours, the old wall looks new again.", "Not wanting to be late, Mai left home at six o'clock."], 0,
  ["<b>Câu sai</b> (đây là đáp án): cơn mưa không thể “nhìn ra ngoài cửa sổ” → hai vế khác chủ ngữ. Sửa: Looking out of the window, I saw that the rain was falling heavily.",
   "Câu đúng: ca sĩ bị phóng viên vây quanh (bị động).",
   "Câu đúng: bức tường được sơn (bị động).",
   "Câu đúng: Mai không muốn trễ (chủ động, phủ định)."], TG5),
]

def quiz(title, items, intro):
    return {"title": title, "intro": intro, "items": items}

MCQI = "<p class='instr'>Choose the best answer.</p>"
FILLI = "<p class='instr'>Give the correct form of the verbs.</p><p>Gõ đáp án vào ô trống (chỉ gõ phần cần điền).</p>"
data = {
 "theory": theory,
 "b1": {"sets": [quiz("Câu 1 – 12", b1, WR)]},
 "b2": {"sets": [
    quiz("A. Câu 1 – 9", b2a, "<p class='instr'>Complete the sentences with the correct form of <i>must, mustn't, have to</i> or <i>don't have to</i>.</p><p>Chú ý thì của câu (quá khứ, câu hỏi) để chia đúng dạng.</p>"),
    quiz("B. Câu 10 – 13", b2b, "<p class='instr'>Rewrite the sentences, using <i>must, mustn't, have to</i> or <i>don't have to</i>.</p><p>Gõ <b>cả câu hoàn chỉnh</b>, kể cả phần đầu câu đã cho.</p>")]},
 "b3": {"sets": [quiz("Câu 1 – 16", b3, MCQI)]},
 "b4": {"sets": [
    quiz("A. Câu 1 – 10", b4a, FILLI),
    quiz("B. Câu 11 – 18", b4b, "<p class='instr'>Rewrite the sentences, using a gerund as the subject or object.</p><p>Gõ <b>cả câu hoàn chỉnh</b>, kể cả phần đầu câu đã cho.</p>")]},
 "b5": {"sets": [
    quiz("A. Câu 1 – 8", b5a, "<p class='instr'>Rewrite the sentences using participle clauses.</p><p>Gõ cả câu hoàn chỉnh.</p>"),
    quiz("B. Câu 9 – 20", b5b, FILLI),
    quiz("C. Câu 21 – 28", b5c, "<p class='instr'>Choose the correct present or past participle to complete each sentence.</p>"),
    quiz("D. Câu 29 – 36", b5d, "<p class='instr'>Choose A, B, C or D. In questions 29–34, choose the correct sentence that is closest in meaning to the given one.</p>")]},
}

# =====================================================================
# PHẦN C – VIẾT ĐOẠN VĂN
# =====================================================================
W1 = """
<h3 class="h3">1. Khung đoạn văn (150 – 180 từ)</h3>
<p>Dạng đề: <i>Do you agree or disagree with the following statement?</i> Chọn <b>một</b> quan điểm và bảo vệ quan điểm đó từ đầu đến cuối. <b>Không cần viết phản đề.</b></p>
<table class="gt stack"><thead><tr><th>Phần</th><th>Nhiệm vụ</th><th>Mẫu câu</th></tr></thead><tbody>
<tr><td><b>1. Câu chủ đề</b><br>1 câu, 15–25 từ</td><td>Nêu rõ đồng ý hay không đồng ý</td><td>I strongly <b>agree / disagree</b> that + S + V … for two main reasons.</td></tr>
<tr><td><b>2. Lí do 1</b><br>3–5 câu, 55–75 từ</td><td>Lí do → giải thích → ví dụ cụ thể</td><td><b>Firstly,</b> S + V …<br><b>This is because</b> S + V …<br><b>For example,</b> S + V …</td></tr>
<tr><td><b>3. Lí do 2</b><br>3–5 câu, 55–75 từ</td><td>Lí do → giải thích → ví dụ cụ thể, kết quả</td><td><b>In addition,</b> S + V …<br><b>This means that</b> S + V …<br><b>For instance,</b> S + V … <b>As a result,</b> S + V …</td></tr>
<tr><td><b>4. Câu kết</b><br>1 câu, 15–25 từ</td><td>Khẳng định lại quan điểm bằng từ ngữ khác</td><td><b>In conclusion,</b> I firmly believe that S + V …</td></tr>
</tbody></table>
<h3 class="h3" style="margin-top:18px">2. Từ nối nên dùng</h3>
<table class="gt stack"><thead><tr><th>Mục đích</th><th>Từ nối</th></tr></thead><tbody>
<tr><td><b>Nêu lí do</b></td><td>Firstly · To begin with · Secondly · In addition · Moreover</td></tr>
<tr><td><b>Giải thích</b></td><td>This is because + S + V · This means that + S + V</td></tr>
<tr><td><b>Nêu ví dụ</b></td><td>For example · For instance · such as + N/V-ing</td></tr>
<tr><td><b>Nêu kết quả</b></td><td>As a result · Therefore · so + S + V</td></tr>
<tr><td><b>Kết luận</b></td><td>In conclusion · To sum up · For these reasons</td></tr>
</tbody></table>
<div class="hk-tip"><b>Lưu ý khi viết</b><ul>
<li>Viết liền thành <b>một đoạn văn</b>, không xuống dòng giữa các ý, không gạch đầu dòng.</li>
<li>Hai lí do phải khác nhau và cùng ủng hộ quan điểm ở câu chủ đề.</li>
<li>Ví dụ cần cụ thể: ai, làm gì, kết quả ra sao.</li>
<li>Không chép lại nguyên văn đề bài; hãy diễn đạt bằng từ ngữ của mình.</li>
<li>Tận dụng ngữ pháp đã ôn để “ghi điểm” ngôn ngữ: V-ing làm chủ ngữ, mệnh đề phân từ, have to / mustn't…</li></ul></div>"""

W2 = """
<h3 class="h3">3. Bài mẫu</h3>
<div class="hk-sample"><p><b>Đề bài:</b> <i>Teenagers should exercise every day. Do you agree or disagree?</i></p>
<p><span class="hk-n">1</span> I strongly agree that teenagers should do some exercise every day for two main reasons. <span class="hk-n">2</span> <b class="lk">Firstly,</b> regular exercise keeps young people fit and healthy. <b class="lk">This is because</b> physical activities help the body burn calories and make the heart and muscles stronger. <b class="lk">For example,</b> my cousin used to get tired easily, but after cycling to school every day for three months, he had much more energy and rarely caught a cold. <span class="hk-n">3</span> <b class="lk">In addition,</b> exercising is one of the best ways to reduce stress. Having many tests to prepare for, students often feel worried and find it hard to sleep. Doing sport gives them a chance to relax and spend time with their friends. <b class="lk">For instance,</b> after playing badminton with my classmates for an hour, I always feel more cheerful and can concentrate better on my homework. <b class="lk">As a result,</b> I finish it faster and go to bed earlier. <span class="hk-n">4</span> <b class="lk">In conclusion,</b> I firmly believe that daily exercise is good for both body and mind, so every student should choose a sport they enjoy.</p>
<p class="meta">171 từ · Các số 1–4 ứng với bốn phần của khung; không viết số vào bài làm.</p></div>
<div class="hk-box"><b>Vì sao bài mẫu đạt điểm cao?</b><ul>
<li>Câu chủ đề nêu rõ quan điểm (<i>strongly agree</i>) và báo trước “two main reasons”.</li>
<li>Mỗi lí do đều có đủ 3 bước: lí do → giải thích (<i>This is because…</i>) → ví dụ cụ thể (người anh họ đạp xe 3 tháng; chơi cầu lông 1 giờ).</li>
<li>Dùng ngữ pháp đã học: <i>Having many tests to prepare for</i> (mệnh đề phân từ), <i>Doing sport gives…</i> (V-ing làm chủ ngữ).</li>
<li>Câu kết diễn đạt lại quan điểm bằng từ khác, không lặp nguyên câu chủ đề.</li></ul></div>
<h3 class="h3" style="margin-top:18px">4. Tiêu chí chấm (1,0 điểm)</h3>
<table class="gt stack"><thead><tr><th>Tiêu chí</th><th>Mô tả</th><th>Điểm</th></tr></thead><tbody>
<tr><td><b>Nội dung</b></td><td>Nêu rõ quan điểm đồng ý hoặc không đồng ý; có ít nhất 2 lí do hợp lí, phù hợp với quan điểm; có dẫn chứng/ví dụ cụ thể minh hoạ cho lí do.</td><td>0,4</td></tr>
<tr><td><b>Bố cục và mạch lạc</b></td><td>Đoạn văn có câu chủ đề, các câu phát triển ý và câu kết; ý được sắp xếp logic; sử dụng từ nối hợp lí (Firstly, In addition, For example, In conclusion, …).</td><td>0,2</td></tr>
<tr><td><b>Ngôn ngữ</b></td><td>Sử dụng từ vựng phù hợp, đa dạng; cấu trúc câu chính xác, có sự đa dạng; ít lỗi ngữ pháp, chính tả, dấu câu (lỗi không làm ảnh hưởng đến việc hiểu nghĩa).</td><td>0,3</td></tr>
<tr><td><b>Hình thức và độ dài</b></td><td>Viết thành một đoạn văn hoàn chỉnh; độ dài đúng yêu cầu 150 – 180 từ.</td><td>0,1</td></tr>
<tr><td><b>Tổng</b></td><td></td><td><b>1,0</b></td></tr>
</tbody></table>
<div class="hk-tip"><b>Lưu ý</b><ul>
<li>Bài viết lạc đề hoặc chép lại đề bài: <b>0 điểm</b>.</li>
<li>Bài viết dưới 100 từ: <b>tối đa 0,5 điểm</b>; bài viết vượt quá 200 từ: <b>trừ 0,1 điểm</b>.</li>
<li>Học sinh có thể đồng ý hoặc không đồng ý; giáo viên chấm theo mức độ thuyết phục của lập luận, không chấm theo quan điểm.</li></ul></div>"""

PROMPTS = [
 ("Teenagers should follow their parents’ advice when choosing a career.", "Đồng ý",
  ["Lí do 1: Bố mẹ có nhiều kinh nghiệm sống, hiểu thị trường việc làm → ví dụ một người thân được bố mẹ phân tích chi phí, yêu cầu của nghề.",
   "Lí do 2: Bố mẹ hiểu rõ điểm mạnh, điểm yếu, tính cách của con → gợi ý nghề phù hợp → con tự tin hơn.",
   "Hướng ngược lại (không đồng ý): nghề là của con – phải hợp đam mê; thế giới nghề nghiệp thay đổi nhanh, nhiều nghề mới bố mẹ chưa biết."],
  "I strongly agree that teenagers should listen to their parents’ advice when they choose a career for two main reasons. Firstly, parents have much more life experience than their children. This is because they have worked for many years and understand the real job market. For example, my cousin wanted to become a pilot, but his father explained the health requirements and the high training costs, so he chose to study aviation engineering instead. In addition, parents know their children’s strengths and weaknesses better than anyone else. This means that they can suggest a job that suits their child’s personality. For instance, my mother noticed that I enjoy explaining lessons to my classmates and encouraged me to become a teacher. As a result, I have become more confident about my future plans. In conclusion, I firmly believe that young people can make wiser career decisions if they take their parents’ advice into consideration."),
 ("Living in a smart city is better than living in the countryside.", "Không đồng ý",
  ["Lí do 1: Nông thôn có môi trường trong lành, ít ô nhiễm → ví dụ ông bà sống ở quê khỏe mạnh.",
   "Lí do 2: Cuộc sống ở quê thư thái, ít áp lực, có thời gian cho gia đình → ví dụ một người chuyển về quê sống vui hơn.",
   "Hướng ngược lại (đồng ý): thành phố thông minh tiện nghi (giao thông, y tế, mua sắm trực tuyến), nhiều cơ hội học tập và việc làm."],
  "I strongly disagree that living in a smart city is better than living in the countryside for two main reasons. Firstly, the countryside offers a cleaner and healthier environment. This is because there are fewer factories and vehicles, so the air and water are much less polluted. For example, my grandparents live in a small village in Quang Nam, and they rarely get ill even though they are over seventy. In addition, life in the countryside is less stressful and more peaceful. This means that people have more time to relax and spend with their families. For instance, my uncle used to work in a busy city, where he spent hours checking emails and apps every day. After moving back to his hometown, he started growing vegetables and going fishing. As a result, he now sleeps better and feels much happier. In conclusion, I firmly believe that the countryside is a better place to live than a modern smart city."),
 ("Taking part in cultural exchange programmes is useful for young people in ASEAN countries.", "Đồng ý",
  ["Lí do 1: Rèn luyện tiếng Anh và kĩ năng giao tiếp (tiếng Anh là ngôn ngữ làm việc của ASEAN) → ví dụ một bạn đi trao đổi ở Singapore, sống với gia đình bản xứ.",
   "Lí do 2: Hiểu và tôn trọng các nền văn hóa khác, kết bạn khắp khu vực → ví dụ trại hè ở Thái Lan: học múa truyền thống, giới thiệu món ăn Việt Nam.",
   "Có thể thêm: tự lập hơn khi sống xa nhà, mở rộng cơ hội học tập sau này."],
  "I strongly agree that cultural exchange programmes are useful for young people in ASEAN countries for two main reasons. Firstly, these programmes help students improve their English and communication skills. This is because English is the working language of ASEAN, so participants have to use it every day. For example, my friend Lan joined a two-week exchange programme in Singapore last summer. Living with a host family, she had to speak English all the time, and her speaking skills improved quickly. In addition, cultural exchanges help young people understand and respect other cultures. This means that they can make friends with people from different backgrounds. For instance, during a youth camp in Thailand, Vietnamese students learnt traditional Thai dances and introduced Vietnamese food to their new friends. As a result, they built friendships that still last today. In conclusion, I firmly believe that taking part in cultural exchange programmes brings young ASEAN people many valuable benefits."),
 ("Schools should ban single-use plastic to protect the environment.", "Đồng ý",
  ["Lí do 1: Giảm lượng rác thải nhựa rất lớn mỗi ngày ở trường → ví dụ trường thay nước đóng chai bằng vòi nước uống miễn phí, rác giảm rõ rệt.",
   "Lí do 2: Hình thành thói quen sống xanh cho học sinh, lan tỏa ra gia đình, cộng đồng → ví dụ bạn bè mang bình nước, hộp cơm riêng; rủ bố mẹ dùng túi vải.",
   "Từ vựng gợi ý: plastic waste, reusable bottle, cloth bag, environmentally friendly, reduce, recycle."],
  "I strongly agree that schools should ban single-use plastic for two main reasons. Firstly, this ban can reduce a huge amount of plastic waste. This is because thousands of students use plastic bottles, straws and bags at school every day. For example, after my school stopped selling bottled water and installed free water fountains, there was much less rubbish in our school bins within a month. In addition, the ban teaches students to form environmentally friendly habits. This means that they will continue to protect the environment outside school. For instance, many of my classmates now bring their own water bottles and lunch boxes wherever they go. Some of them have even persuaded their parents to use cloth bags when shopping at the market. As a result, the whole community becomes greener. In conclusion, I firmly believe that banning single-use plastic in schools is a simple but effective way to protect our planet."),
]

def wc(s): return len(s.split())

practice_html = ["<h3 class='h3'>5. Đề luyện tập</h3><p class='instr'>Write a paragraph (150 – 180 words) to give your opinion on each statement. Do you agree or disagree?</p><p>Với mỗi đề: đọc dàn ý gợi ý → tự viết vào ô (web tự đếm số từ và lưu nháp trên máy em) → mở bài mẫu để so sánh. Bài mẫu chỉ là một cách viết; em có thể chọn quan điểm ngược lại.</p>"]
for i, (st, side, outline, sample) in enumerate(PROMPTS, 1):
    n = wc(sample)
    assert 150 <= n <= 180, (i, n)
    practice_html.append(
     f"<div class='hk-prompt'><div class='hk-ph'><span class='hk-n'>{i}</span><b>{st}</b></div>"
     f"<details><summary>Dàn ý gợi ý ({side})</summary><ul>{''.join(f'<li>{o}</li>' for o in outline)}</ul></details>"
     f"<textarea class='wc' data-draft='hk1-p{i}' rows='7' placeholder='Viết đoạn văn của em ở đây…' aria-label='Bài viết đề {i}'></textarea>"
     f"<div class='wcn'><span>0</span> từ · mục tiêu 150 – 180 từ</div>"
     f"<details><summary>Xem bài mẫu ({n} từ)</summary><div class='hk-sample'><p>{sample}</p></div></details></div>")

data["para"] = {"sets": [
    {"title": "Khung & từ nối", "intro": W1},
    {"title": "Bài mẫu & tiêu chí chấm", "intro": W2},
    {"title": "Luyện viết 4 đề", "intro": "".join(practice_html)},
]}

out = os.path.join(os.path.dirname(__file__), "..", "data", "hk1.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
tot = sum(len(s.get("items", [])) for k in data for s in data[k]["sets"])
print("OK", out, "câu hỏi:", tot, "| số từ bài mẫu:", [wc(p[3]) for p in PROMPTS])
