![Mentor and student at one Mac in a Bangkok studio — maps, ink, rain on the river, two small ink-wash familiars. Illustration only; no interface and no title card.](docs/hero-banner.png)

A mentor and a student, one Mac, a city outside the window. The banner is illustration only — no live UI, no HUD, no title overlay.

# Dr Non's Vibe Coding Stack

**The Thinker → Doer operating system for building and shipping real software with AI agents.**

[![Validate skills repository](https://github.com/Nonarkara/dr-non-vibecoding-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/Nonarkara/dr-non-vibecoding-skills/actions/workflows/validate.yml)
[![Skills: 184](https://img.shields.io/badge/skills-184-F59E0B)](skills/)
[![Playbooks: 17](https://img.shields.io/badge/playbooks-17-1A1A1A)](playbooks/)
[![Templates: 21](https://img.shields.io/badge/templates-21-0F766E)](templates/)
[![License: MIT](https://img.shields.io/badge/license-MIT-1A1A1A)](LICENSE)

**184 skills** · **17 playbooks** · **14 references** · **21 templates**

A fork-and-use stack in plain Markdown. Skills need no
runtime; executable helpers list their own. Most rules come
from live civic systems, and security guides are preventive
controls rather than a claim that every check is deployed.

*Renamed September 2026 from `dr-non-vibecoding-skills` to
Dr Non's Vibe Coding Stack. The GitHub URL and plugin ID
stay unchanged so existing clones and installs keep working.*

[International briefs](#international-principle-briefs) · [Start](#choose-your-starting-path) · [How it works](#how-the-system-works) · [Reading & design law](#design-and-reading-law) · [Security](#security-source-to-edge) · [What's inside](#tour-of-the-codebase) · [Playbooks](#playbooks) · [Fork it](#make-it-yours)

**Author.** [Non Arkaraprasertkul](https://github.com/Nonarkara) (Nonarkara) — architect, urban anthropologist, civic-studio practice at **Axiom X Co., Ltd.**, Bangkok.

Independent. Built for a **Thai–English** practice, open to everyone. Not an official depa, ASEAN, or municipal product.

---

## International principle briefs

Paste any single block below into a capable LLM — even without
cloning this repository — to transfer the operating rules of
this stack. Each cell stays narrow so your eyes never drop
off a wide line.

<table>
<tr>
<td width="50%" valign="top">
<b>English</b><br>
Treat the human as director (intent, domain truth, taste,
risk, done) and the AI agent as executor (syntax, tool calls,
surgical diffs, tests). Keep persistent repo contracts
(<code>AGENTS.md</code> / <code>CLAUDE.md</code>) so earned
work is never deleted as cleanup. Ship via CPDT — Commit,
Push, Deploy, Test on the live URL; localhost never counts.
Report Succeeded, Failed, Skipped, Unverified. Give every
metric <code>{source, tier, age}</code>; never invent a
number. Reject AI slop: size every box to its content
(MSH &amp; bento law), cap prose at 50–75 characters
(10–13 words/line), and balance wide screens with
double-page spreads or proportional bento grids. Keep zero
secrets in git, verify eight security boundaries, add
runaway-cost guards, and run plain Markdown with zero
runtime across Claude Code, Cursor, Codex, Gemini CLI, and
Antigravity.
</td>
<td width="50%" valign="top">
<b>ไทย (Thai)</b><br>
ให้มนุษย์เป็นผู้กำกับ (กำหนดเจตนา ความจริงเชิงพื้นที่ รสนิยม
ความเสี่ยง และนิยามของคำว่าเสร็จ) และให้เอเจนต์ AI เป็นผู้ลงมือ
(เขียนโค้ด เรียกเครื่องมือ แก้เฉพาะจุด และรันทดสอบ) เก็บสัญญา
ประจำโปรเจกต์ไว้ในไฟล์ <code>AGENTS.md</code> หรือ
<code>CLAUDE.md</code> เพื่อปกป้องงานที่ทำไว้แล้ว ห้ามลบทิ้ง
อ้างว่าจัดระเบียบ ส่งมอบด้วยวงจร CPDT (Commit, Push, Deploy,
Test บน URL จริง — localhost ไม่นับ) รายงานแยกสี่ช่อง: สำเร็จ
ล้มเหลว ข้าม และยังไม่ยืนยัน ตัวเลขทุกค่าต้องระบุ
<code>{source, tier, age}</code> ห้ามแต่งตัวเลขเอง ตัดงาน AI
สำเร็จรูปทิ้ง: กล่องพอดีเนื้อหา (กฎ MSH และเบนโตะ) จำกัดความยาว
บรรทัด 50–75 ตัวอักษร (10–13 คำต่อบรรทัด) และจัดสมดุลหน้ากว้าง
ด้วยเลย์เอาต์หน้าคู่หรือกริดเบนโตะตามสัดส่วน ห้ามเก็บความลับ
ใน git ตรวจสอบขอบเขตความปลอดภัยทั้งแปดชั้น ใส่ตัวกันงบบานปลาย
และใช้ Markdown ล้วนไม่พึ่งรันไทม์ร่วมกับ Claude Code, Cursor,
Codex, Gemini CLI และ Antigravity
</td>
</tr>
<tr>
<td width="50%" valign="top">
<b>繁體中文 (Traditional Chinese)</b><br>
由人類擔任導演（掌握意圖、領域真相、品味、風險與完成標準），
AI 代理擔任執行者（負責語法、工具呼叫、精準差異修改與測試）。
透過持續保存的專案契約（<code>AGENTS.md</code>／
<code>CLAUDE.md</code>）保護既有成果，絕不以「清理」為名刪除
可用功能。以 CPDT 流程交付：Commit、Push、Deploy、並在真實
網址進行 Test；本機 localhost 永遠不算完成。回報分四欄：
成功、失敗、略過、未驗證。每個指標必帶
<code>{source, tier, age}</code>，嚴禁編造數字。拒絕 AI 廉價
樣板：遵循 MSH 與便當盒比例原則讓框體貼合內容，內文行寬控制
在 50–75 字元（英文約 10–13 字／行，中文約 30–45 字），
寬螢幕以雙頁對開或比例便當格維持平衡。嚴禁將密鑰放入 git，
驗證八層安全邊界與失控成本防護，以純 Markdown、零執行環境
跨平台運作於 Claude Code、Cursor、Codex、Gemini CLI 與
Antigravity。
</td>
<td width="50%" valign="top">
<b>日本語 (Japanese)</b><br>
人間はディレクター（意図、現場の事実、美意識、リスク、完了条件）、
AIエージェントは実行役（構文、ツール呼び出し、最小差分、テスト）
と役割を分ける。永続的な契約ファイル（<code>AGENTS.md</code>／
<code>CLAUDE.md</code>）で既存の成果を守り、「整理」の名目で動く
機能を消さない。納品は必ず CPDT（Commit・Push・Deploy・本番URL
での Test）で行い、localhost は完了とみなさない。報告は成功・失敗・
スキップ・未検証の4区分とし、すべての数値に
<code>{source, tier, age}</code> を付け、数字を捏造しない。AI風の
惰性デザインを排し、MSHと弁当箱の法則で枠を中身に合わせ、本文は
1行50〜75文字（英語で10〜13語／行）に抑えて見開きや比率を揃えた
弁当グリッドで整える。git に秘密情報を残さず、8つのセキュリティ
境界と課金暴走防止を検証する。ランタイム不要の純粋な Markdown で
Claude Code・Cursor・Codex・Gemini CLI・Antigravity に対応する。
</td>
</tr>
<tr>
<td width="50%" valign="top">
<b>한국어 (Korean)</b><br>
사람은 디렉터(의도, 도메인 사실, 취향, 위험, 완료 기준)를 맡고,
AI 에이전트는 실행자(구문, 도구 호출, 최소 diff, 테스트)를 맡는다.
<code>AGENTS.md</code>/<code>CLAUDE.md</code> 같은 영속 계약
파일로 검증된 기능을 보호하고, 정리라는 이름으로 동작하는 코드를
지우지 않는다. 배포는 반드시 CPDT(Commit, Push, Deploy, 실제 URL
Test)로 증명하며 localhost는 완료가 아니다. 결과는 성공·실패·건너뜀·
미검증 네 칸으로 보고하고, 모든 지표에
<code>{source, tier, age}</code>를 붙이며 수치를 지어내지 않는다.
AI 양산형 UI를 거부하고 MSH와 도시락(bento) 원칙으로 상자를 내용에
맞추며, 본문 한 줄을 50–75자(영어 10–13단어)로 제한하고 넓은 화면은
양면 펼침이나 비례형 벤토 그리드로 균형을 잡는다. git에 비밀키를
두지 않고 8개 보안 경계와 비용 폭주 방지를 검증한다. 런타임 없는
순수 Markdown으로 Claude Code, Cursor, Codex, Gemini CLI,
Antigravity 어디서나 작동한다.
</td>
<td width="50%" valign="top">
<b>Deutsch (German)</b><br>
Der Mensch führt Regie (Absicht, Fachwahrheit, Geschmack,
Risiko, Fertigstellungsgrad), der KI-Agent setzt um (Syntax,
Tool-Aufrufe, präzise Diffs, Tests). Dauerhafte
Projektverträge (<code>AGENTS.md</code> /
<code>CLAUDE.md</code>) schützen gewachsene Funktionen;
nichts Laufendes wird als „Aufräumen“ gelöscht. Ausgeliefert
wird über CPDT — Commit, Push, Deploy und Test auf der
Live-URL; localhost zählt nie. Berichte trennen strikt in
Erledigt, Fehlgeschlagen, Übersprungen und Unverifiziert.
Jede Kennzahl trägt <code>{source, tier, age}</code>;
erfundene Zahlen sind verboten. Kein KI-Einheitsdesign:
Jede Box passt zu ihrem Inhalt (MSH- und Bento-Gesetz),
Fließtext bleibt bei 50–75 Zeichen (10–13 Wörter/Zeile),
und breite Bildschirme nutzen Doppelseiten oder proportionale
Bento-Raster. Keine Secrets in git, acht Sicherheitsgrenzen
prüfen, Kosten-Schutzschalter setzen. Reines Markdown ohne
Runtime für Claude Code, Cursor, Codex, Gemini CLI und
Antigravity.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<b>Français (French)</b><br>
L'humain réalise (intention, vérité métier, goût, risque,
définition du terminé) et l'agent IA exécute (syntaxe, appels
d'outils, diffs chirurgicaux, tests). Des contrats durables
(<code>AGENTS.md</code> / <code>CLAUDE.md</code>) protègent
le travail acquis : aucune fonction active n'est supprimée
sous prétexte de nettoyage. On livre par CPDT — Commit, Push,
Deploy, Test sur l'URL en ligne ; localhost ne compte jamais.
Chaque compte rendu distingue Réussi, Échoué, Ignoré et Non
vérifié. Chaque chiffre porte <code>{source, tier, age}</code>,
sans statistique inventée. Pas de design IA générique : chaque
boîte s'ajuste à son contenu (lois MSH et bento), la ligne de
texte reste à 50–75 caractères (10–13 mots), et les grands
écrans s'équilibrent en double page ou en grille bento
proportionnelle. Zéro secret dans git, huit frontières de
sécurité vérifiées, garde-fous de coûts. Markdown pur sans
runtime pour Claude Code, Cursor, Codex, Gemini CLI et
Antigravity.
</td>
<td width="50%" valign="top" dir="rtl">
<b>العربية (Arabic)</b><br>
يتولى الإنسان التوجيه (النية، حقيقة المجال، الذوق، المخاطر،
ومعيار الإنجاز)، بينما ينفذ وكيل الذكاء الاصطناعي (الصياغة،
استدعاء الأدوات، التعديلات الدقيقة، والاختبارات). تحفظ عقود
المشروع الدائمة (<code>AGENTS.md</code> /
<code>CLAUDE.md</code>) العمل المُنجز فلا تُحذف أي ميزة فعالة
بدعوى التنظيف. يتم التسليم عبر CPDT: Commit وPush وDeploy
وTest على الرابط الحي، ولا يُعد localhost إنجازاً. يُرفع
التقرير في أربع خانات: نجح، فشل، تُخطي، وغير مُتحقق منه.
يحمل كل رقم <code>{source, tier, age}</code> دون اختلاق أي
إحصاء. يُرفض التصميم النمطي: كل صندوق على قدر محتواه
(قانون MSH والبنتو)، وطول السطر 50–75 حرفاً (10–13 كلمة)،
وتُوازن الشاشات العريضة بصفحتين متقابلتين أو شبكة بنتو
متناسبة. لا أسرار في git، مع فحص ثمانية حدود أمنية وحراس
ضد تضخم التكاليف. ملفات Markdown خالصة بلا بيئة تشغيل عبر
Claude Code وCursor وCodex وGemini CLI وAntigravity.
</td>
</tr>
</table>

---

## Why vibe-coded projects fail

Generating five hundred lines takes seconds. Keeping a real
product alive is the hard part. Most failures trace to five
repeatable gaps, not weak models.

<table>
<tr>
<th width="50%" align="left">What breaks by default</th>
<th width="50%" align="left">What this stack enforces</th>
</tr>
<tr>
<td width="50%" valign="top">
<b>Agent amnesia.</b> Every new chat forgets your ports,
conventions, deploy command, and past failures.
</td>
<td width="50%" valign="top">
<b>Three-tier memory.</b> Repo contracts
(<code>AGENTS.md</code> / <code>CLAUDE.md</code>),
<code>docs/lessons/</code>, and an optional Obsidian vault.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<b>Silent deletion.</b> An agent "cleans up" a working map,
fallback, or route while fixing an unrelated typo.
</td>
<td width="50%" valign="top">
<b>Anti-regression.</b> Sacred items listed by name, 30%
collapse warning, and diff-first review.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<b>Localhost illusions.</b> The summary says "done" while
production serves a stale bundle or dead API.
</td>
<td width="50%" valign="top">
<b>CPDT live proof.</b> Commit, Push, Deploy, Test on the
live URL. Four-bucket honesty report with Unverified listed.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<b>AI slop and tiring lines.</b> Purple cards, empty space,
and 100-character lines that kill comprehension.
</td>
<td width="50%" valign="top">
<b>Design and reading law.</b> MSH, bento proportions,
50–75 chars/line (10–13 words), double-page spreads,
rendered screenshots reviewed by another agent.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<b>Leaked keys and surprise bills.</b> Secrets land in git;
an unguarded alarm or API loop runs up cloud charges.
</td>
<td width="50%" valign="top">
<b>Source-to-edge safety.</b> Pre-commit secret scan,
eight security boundaries, and runaway-cost guards.
</td>
</tr>
</table>

---

## Choose your starting path

Pick the door that matches what you have right now. No door
locks you out of the others.

```mermaid
flowchart LR
  Start(["Start here"]) --> D1["10 sec · No install\nPaste HANDSHAKE.md"]
  Start --> D2["3 min · Zero code\ninit-project dashboard"]
  Start --> D3["60 sec · Full stack\nbecome-builder"]
  Start --> D4["Own brand · Fork\nmake-it-mine.sh"]

  D1 --> R1["Better agent today"]
  D2 --> R2["Live index.html + contracts"]
  D3 --> R3["All skills on every host"]
  D4 --> R4["Your stack, attribution kept"]

  style Start fill:#141414,stroke:#f59e0b,color:#e8e8e8
  style D1 fill:#1a1a1a,stroke:#262626,color:#e8e8e8
  style D2 fill:#1a1a1a,stroke:#262626,color:#e8e8e8
  style D3 fill:#1a1a1a,stroke:#f59e0b,color:#e8e8e8
  style D4 fill:#1a1a1a,stroke:#262626,color:#e8e8e8
  style R1 fill:#0d2a1c,stroke:#10b981,color:#e8e8e8
  style R2 fill:#0d2a1c,stroke:#10b981,color:#e8e8e8
  style R3 fill:#0d2a1c,stroke:#10b981,color:#e8e8e8
  style R4 fill:#0d2a1c,stroke:#10b981,color:#e8e8e8
```

<table>
<tr>
<td width="50%" valign="top">
<b>Path A — Try it in 10 seconds (no install)</b><br><br>
Open ChatGPT, Gemini, Claude, Cursor, or Codex and paste
<a href="HANDSHAKE.md">HANDSHAKE.md</a> as your first
message. One file transfers the authority boundary, how to
read a compressed brief, and the eight non-negotiable defects:
never invent a number, localhost is never done, read the diff
not the summary, and report the unverified bucket.<br><br>
Best when you are on someone else's laptop or testing the
method before installing anything.
</td>
<td width="50%" valign="top">
<b>Path B — Zero-code starter dashboard (3 minutes)</b><br><br>
Manual coding is stick-shift driving. This setup puts you in
the director's seat: the agent handles syntax and commands;
you set destination, speed, energy source, and taste.
Bootstrap a working dark-mode dashboard pulling live public
feeds (weather, earthquakes, FX) with zero API keys:<br><br>
<code>git clone https://github.com/Nonarkara/dr-non-vibecoding-skills.git</code><br>
<code>cd dr-non-vibecoding-skills</code><br>
<code>./setup.sh --init-project ~/Projects/my-app --name "Civic Pulse" --desc "Real-time municipal telemetry" -y</code><br>
<code>open ~/Projects/my-app/index.html</code>
</td>
</tr>
</table>

Then open `~/Projects/my-app` in **Claude Code**, **Cursor**,
or **Antigravity** and direct in plain English:

> *"Update index.html: replace the currency card with a live
> Bitcoin ticker from CoinGecko, and switch weather to Bangkok."*

### Path C — Become Dr Non the Builder (full install)

```bash
git clone https://github.com/Nonarkara/dr-non-vibecoding-skills.git
cd dr-non-vibecoding-skills
bash scripts/doctor.sh
./setup.sh --become-builder
```

The installer prepares the Claude, shared `.agents`, and
user-level Cursor skill paths; it adds Gemini, Antigravity,
Hermes, and OpenCode paths when their config folders exist.
That is path preparation, not binary detection or proof of
activation — restart your agent and confirm it lists a skill.

After install, take three moves:
1. **Scaffold a contract** (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`).
2. **Pass the Mama Rule** with a real older nontechnical user,
   then run a multi-persona walkthrough
   ([`human-walkthrough`](skills/human-walkthrough/SKILL.md)).
3. **Run a hindsight review** after real use
   ([`power-of-hindsight`](skills/power-of-hindsight/SKILL.md)).

Standing contract for every agent:
[`agent-instructions/MASTER.md`](agent-instructions/MASTER.md)
(one file, symlinked per host). Per-repo facts live in
[`agent-instructions/REPO-TEMPLATE.md`](agent-instructions/REPO-TEMPLATE.md).

**Environment note.** Bash, Git, and Python 3 support the
bootstrap workflow; Node.js is also needed for `make test`.
Skills are plain Markdown with no runtime. Windows shell
scripts require WSL or a Bash shell. Local models, voice,
bots, shared memory, and cloud deploys are optional add-ons.

---

## How the system works

You do not need a twenty-person venture-backed engineering
team. Like Andrej Karpathy's `micrograd` and `nanoGPT` stripped
deep learning to first principles, this stack strips agentic
shipping down to contracts, checks, and memory.

### The Thinker → Doer operating loop

```mermaid
flowchart TD
  subgraph Thinker ["1 · Thinker (Human Director)"]
    H1["Domain truth & problem"] --> H2["Taste, risk & invariants"]
  end

  subgraph OS ["2 · Operating System (This Repo)"]
    H2 --> C1["AGENTS.md · CLAUDE.md · GEMINI.md"]
    C1 --> C2["Skills · Playbooks · Shared memory"]
  end

  subgraph Agents ["3 · Agent Fleet (Executor)"]
    C2 --> A1["Claude · Codex · Cursor · Gemini · Antigravity"]
  end

  subgraph Gates ["4 · Production Spine & Gates"]
    A1 --> G1["Cloud Run / Firebase ($0 idle)"]
    A1 --> G2["Stripe webhooks & entitlements"]
    A1 --> G3["AppSec & runaway-cost guards"]
  end

  subgraph Loop ["5 · Doer Loop (Live Proof)"]
    G1 & G2 & G3 --> L1["CPDT live URL test"]
    L1 --> L2["Human walkthrough"]
    L2 --> L3["Power of hindsight"]
    L3 -.-> C2
  end

  style Thinker fill:#141414,stroke:#f59e0b,color:#e8e8e8
  style OS fill:#1a1a1a,stroke:#0f766e,color:#e8e8e8
  style Agents fill:#1e1e1e,stroke:#3b82f6,color:#e8e8e8
  style Gates fill:#0d2a1c,stroke:#10b981,color:#e8e8e8
  style Loop fill:#1c1024,stroke:#a855f7,color:#e8e8e8
```

### The five gates before "done"

```mermaid
flowchart LR
  G1["1 · Plan\nScope & risk"] --> G2["2 · Craft\nAnti-slop & 50–75ch"]
  G2 --> G3["3 · Safety\n8 bounds & cost"]
  G3 --> G4["4 · CPDT\nLive URL test"]
  G4 --> G5["5 · Report\nDiff & 4 buckets"]

  style G1 fill:#1a1a1a,stroke:#262626,color:#e8e8e8
  style G2 fill:#1a1a1a,stroke:#f59e0b,color:#e8e8e8
  style G3 fill:#1a1a1a,stroke:#262626,color:#e8e8e8
  style G4 fill:#0d2a1c,stroke:#10b981,color:#e8e8e8
  style G5 fill:#1a1a1a,stroke:#262626,color:#e8e8e8
```

<table>
<tr>
<td width="50%" valign="top">
<b>The director's four decisions</b><br><br>
<b>1. Destination.</b> What problem, what user, what outcome.<br>
<b>2. Speed and risk.</b> Velocity vs blast radius
(<a href="skills/risk-posture/SKILL.md">risk-posture</a>).<br>
<b>3. Energy source.</b> Local Ollama, free API tiers
(<a href="skills/free-api-keys/SKILL.md">free-api-keys</a>),
or scale-to-zero Cloud Run
(<a href="skills/google-cloud-run/SKILL.md">google-cloud-run</a>).<br>
<b>4. Look and feel.</b> Design law
(<a href="skills/axiom-design-core/SKILL.md">axiom-design-core</a>),
honest numbers, and zero invented claims.
</td>
<td width="50%" valign="top">
<b>Read next</b><br><br>
<a href="ABOUT.md"><b>ABOUT.md</b></a> — the author, the
10-year writing practice at
<a href="https://nonharvard.wordpress.com">nonharvard.wordpress.com</a>,
and the seven core components that became these skills.<br><br>
<a href="JOURNAL.md"><b>JOURNAL.md</b></a> — the flight
recorder: what changed, why, the diff, and tags.<br><br>
<a href="playbooks/16-the-philosophical-spine.md"><b>Playbook 16</b></a>
— five philosophical layers, five moves, eight cyber-hygiene
rules, and six off-grid rules.
</td>
</tr>
</table>

---

## Design and reading law

Every visual surface in this practice follows one law: empty
space is a decision, and long lines break comprehension.
When a reader tracks past ~14 words left to right, focus
tilts downward like walking a pirate's plank.

<table>
<tr>
<td width="50%" valign="top">
<b>Reading measure (50–75 chars/line)</b><br><br>
In English (average word ≈ 5 letters + space):<br>
• <b>10–12 words/line</b> — good (50–65 chars)<br>
• <b>13–14 words/line</b> — okay (65–75 chars)<br>
• <b>15+ words/line</b> — tiring; re-wrap or split<br><br>
<b>A4 print math (210 mm wide, 20–25 mm margins):</b><br>
• 10 pt single column = 160–170 mm → 90–100 chars
(<b>15–17 words/line</b>, too wide). Fix with wider margins,
<b>two columns / double-page spreads</b>, or a
<b>105–120 mm</b> text measure.<br>
• 12 pt single column = <b>12–14 words/line</b>
(acceptable, near the upper limit).<br>
• Thai and CJK keep the same physical measure
(~30–45 Chinese characters).
</td>
<td width="50%" valign="top">
<b>Bento boxes and balanced composition</b><br><br>
Short measures leave spare horizontal room. Never leave a
dead void or strand a narrow column alone on a wide screen.<br><br>
• <b>Double-page reading spreads:</b> place prose beside its
diagram, evidence table, or companion notes.<br>
• <b>Bento law (hole fits the food):</b> each box stays
≤1.6× the height and ≤2× the width of its content, with one
lead compartment ≥1.8× the next cell. Unequal food gets a
bento; equal food gets a plain list.<br>
• <b>CSS tokens:</b> <code>--measure-prose: 62ch</code> and
<code>--measure-narrow: 48ch</code> ship inside
<a href="templates/design-tokens.css.template">design-tokens.css.template</a>.
</td>
</tr>
</table>

### Composition rules and verification tools

- **[`ANTI-SLOP.md`](ANTI-SLOP.md)** — hard limits per screen,
  the reading-measure rule, map-first rule, and `slop-lint`.
- **[`ANTI-SPATIAL-HALLUCINATION.md`](ANTI-SPATIAL-HALLUCINATION.md)**
  — MSH, glance path, kinetic grid, image roles, and overlays.
- **[`DECISION-GEOMETRY.md`](DECISION-GEOMETRY.md)** — fix
  oversized intros, sibling-stretched maps, and split actions;
  measure with [`tools/decision-geometry/`](tools/decision-geometry/README.md).
- **[`anti-slop-design`](skills/anti-slop-design/SKILL.md)**
  + **[`bauhaus-human-design`](skills/bauhaus-human-design/SKILL.md)**
  — shipped with the install. Includes the
  [credited Ruttl source map](skills/bauhaus-human-design/references/ruttl-composition.md)
  and downloadable
  [composition brief](skills/bauhaus-human-design/assets/composition-brief.md).
  Neither a lint score nor a blank worksheet proves taste.

---

## Security: source to edge

Start with
[the full-stack security release playbook](playbooks/17-security-from-source-to-edge.md).
It maps browser, API, identity, data, supply chain, edge,
agents, and operations to negative tests and an evidence
ledger. New scaffolds start with all eight boundaries
**unverified**. Inventory validation is not release clearance.

- [`cloudflare-security`](skills/cloudflare-security/SKILL.md)
  — authenticated ingress, origin/alias checks, private
  storage, edge controls, and cost-abuse limits.
- [`claude-security`](skills/claude-security/SKILL.md)
  — permissions, isolation, official security plugins,
  trusted-PR review, and enforcement limits.
- [`strix-authorized-pentest`](skills/strix-authorized-pentest/SKILL.md)
  — scoped staging tests, isolated targets, budgets, and
  incomplete-run checks.
- [`cf-runaway-cost`](skills/cf-runaway-cost/SKILL.md)
  — catch recursive Durable Object alarms, unguarded crons,
  and runaway Workers/KV/D1/R2 billing before deploy.

Cloudflare's
[security-audit-skill](https://github.com/cloudflare/security-audit-skill)
informs the coverage-led audit method in
[`cso`](skills/cso/SKILL.md). Upstream packs, plugins,
credentials, paid calls, and account changes are opt-in.
Nothing here guarantees complete security or configures your
production account.

---

## Tour of the codebase

```mermaid
flowchart TB
  S["184 skills"] --> A["Your agent"]
  P["17 playbooks"] --> A
  R["14 refs"] --> A
  T["21 templates"] --> A
  A --> W["Project contract"]
  W --> D["Deploy script"]
  D --> V["Verify live"]
  V --> H["Walkthrough"]
  H --> L["Hindsight reconstruct"]
```

```
dr-non-vibecoding-skills/
├── skills/             # 184 skills — plain Markdown + YAML frontmatter
├── playbooks/          # 17 playbooks — incidents & architecture deep-dives
├── reference/          # 14 references — GCP, Stripe, AppSec, APIs, datasets
├── templates/          # 21 templates — drop-in contracts, scripts & UI
├── scripts/            # bash & python tools (setup, install, validate, relay)
├── docs/               # deck, lessons, relay ledger, hero illustration
├── agent-instructions/ # MASTER.md for all agents, REPO-TEMPLATE.md per repo
├── HANDSHAKE.md        # One paste. Works in any agent, zero install
├── FORK.md             # Make it yours: three tiers, attribution kept
├── ANTI-SLOP.md        # Hard screen limits & reading-measure law
├── DECISION-GEOMETRY.md# Task geometry & regression-budget law
├── AGENTS.md           # Contract mirror (Codex, Cursor, Gemini, others)
├── BLUEPRINT.md        # Agent-driven project bootstrap paste
├── CATALOG.md          # Complete routing inventory of all 184 skills
├── CONTRIBUTORS.md     # Human author and AI collaborator provenance
└── QUICKSTART.md       # Hands-on guide after installation
```

### The four core shapes

| Shape | Count | What it is | When to open it |
|---|---|---|---|
| [`skills/`](skills/) | 184 `SKILL.md` files | Standing operational rules loaded on demand | Agent triggers on a task or keyword |
| [`playbooks/`](playbooks/) | 17 narratives | Field experience and production failures | Read once for the reasoning behind rules |
| [`reference/`](reference/) | 14 docs | Recipes: Cloud Run, Stripe, free APIs, datasets, AppSec | Consult during stack or vendor setup |
| [`templates/`](templates/) | 21 drop-ins | Contracts, deploy scripts, starter dashboard, tokens, SQLite | Copy into your new project repo |

### Out of the box, plug and play

`scripts/new-project.sh` and `./setup.sh --init-project` ship
runnable code, not only docs:

| Asset | What it does | Rule enforced |
|---|---|---|
| `templates/secrets-audit.sh.template` | Scans keys, plaintext `http://`, missing CSP, committed `.env` (exit 0/1/2) | **No secret ships.** Pre-commit + CI |
| `templates/database-bootstrap.py.template` | Zero-dep SQLite CLI (`events` / `runs` / `observations`, append-only, JSON export) | **Always build a database.** |
| `templates/component-library.html.template` | Copy-paste UI blocks using canonical tokens and `--measure-prose` | **The page is the system.** |
| `templates/starter-dashboard.html.template` | Live-data dark starter dashboard (0 radius, one amber accent, zero deps) | **Ship the surface, not a slide.** |
| `templates/design-tokens.css.template` | Rams/Braun CSS variables including `--measure-prose` and `--measure-narrow` | **One source for tokens.** |
| `templates/verify.sh.template` | Checks contracts, staged secrets, 30% collapse rule, type-check, pytest | **Verify before commit.** |
| `setup.sh` | One command for skill install, scaffold, deploy, and audit | **Four shapes in one loop.** |

The contract is the executable anchor. Without it, skills
are essays. With it, decisions happen once:

```text
C — Commit    git commit -m "<type>(<scope>): <sentence>"
P — Push      git push origin <branch>
D — Deploy    the one scripted command — never typed from memory
T — Test      curl the live URL; grep for the new bytes
```

Localhost is never a deliverable. See
[`ship-discipline`](skills/ship-discipline/SKILL.md).

---

## Complete Thinker-to-Doer capability map

Grouped by decision domain so you never hunt through one wall
of rows. Full inventory: [`CATALOG.md`](CATALOG.md).

### Core engineering, workflow & multi-agent

| Pattern | Skill(s) | What changes here |
|---|---|---|
| Explicit assumptions & surgical edits | [`karpathy-guidelines`](skills/karpathy-guidelines/SKILL.md) | Compact coding baseline with upstream MIT credit. |
| Think → plan → review → QA → ship | [`design-thinking-vibecoding`](skills/design-thinking-vibecoding/SKILL.md) · [`planning-discipline`](skills/planning-discipline/SKILL.md) · [`adversarial-review`](skills/adversarial-review/SKILL.md) · [`browser-as-t`](skills/browser-as-t/SKILL.md) · [`see-and-revise`](skills/see-and-revise/SKILL.md) · [`ship-discipline`](skills/ship-discipline/SKILL.md) | Closes with [`human-walkthrough`](skills/human-walkthrough/SKILL.md) (Mama Rule + 3 personas) and [`power-of-hindsight`](skills/power-of-hindsight/SKILL.md). |
| Persistent cross-agent memory | [`agent-memory`](skills/agent-memory/SKILL.md) · [`shared-memory-hub`](skills/shared-memory-hub/SKILL.md) | Lessons move from repo contracts to an Obsidian vault via `obsidian-bridge` MCP. |
| Proof & honest reporting | [`result-honesty`](skills/result-honesty/SKILL.md) · [`wrong-green`](skills/wrong-green/SKILL.md) · [`deploy-verification`](skills/deploy-verification/SKILL.md) | Succeeded / Failed / Skipped / Unverified; rejects green checks measuring the wrong thing. |
| Multi-agent coordination | [`staff-swarm`](skills/staff-swarm/SKILL.md) · [`subagent-routing`](skills/subagent-routing/SKILL.md) | Token tiers (Flash bulk, Pro/Sonnet adapters, Opus architecture) with bounded briefs. |
| Eleven-second prompting | [`prompt-like-dr-non`](skills/prompt-like-dr-non/SKILL.md) · [`HANDSHAKE.md`](HANDSHAKE.md) | Nine compressed prompt patterns and the failure mode of misreading each. |
| Cross-vendor handoffs | [`agent-relay`](skills/agent-relay/SKILL.md) · [`scripts/relay.sh`](scripts/relay.sh) | Baton, append-only ledger, `Relay-*` trailers; read diff before summary. |
| Four-layer anti-slop pipeline | [`slop-detect-stack`](skills/slop-detect-stack/SKILL.md) · [`code-slop-patterns`](skills/code-slop-patterns/SKILL.md) · [`pr-slop-patterns`](skills/pr-slop-patterns/SKILL.md) · [`no-ai-tells`](skills/no-ai-tells/SKILL.md) · [`slop-detect`](skills/slop-detect/SKILL.md) · [`no-design-tells`](skills/no-design-tells/SKILL.md) | 12 deterministic code rules, 8 PR-metadata checks, prose and UI gates. Sources: `scanaislop/aislop`, `peakoss/anti-slop`, `hardikpandya/stop-slop` (MIT). |

### Design, typography, anti-slop & accessibility

| Pattern | Skill(s) | What changes here |
|---|---|---|
| Interfaces anyone can operate | [`accessible-by-default`](skills/accessible-by-default/SKILL.md) | Keyboard, 4.5:1 contrast, 44px isolated targets, table beside every chart. |
| Design system agents can't flatten | [`axiom-design-core`](skills/axiom-design-core/SKILL.md) · [`design-dna`](skills/design-dna/SKILL.md) · [`design-registers`](skills/design-registers/SKILL.md) | 0 radius, hairlines over shadows, one amber accent (`#f59e0b`), `axiom-audit`. |
| Kill machine tells | [`no-ai-tells`](skills/no-ai-tells/SKILL.md) · [`no-design-tells`](skills/no-design-tells/SKILL.md) · [`ninja-innovation`](skills/ninja-innovation/SKILL.md) · [`cognition-first`](skills/cognition-first/SKILL.md) | Strips AI prose and UI clichés; prefers the 5-line move over 500-line sprawl. |
| Content-led composition | [`bauhaus-human-design`](skills/bauhaus-human-design/SKILL.md) · [`anti-slop-design`](skills/anti-slop-design/SKILL.md) | Authored composition, 50–75 char lines, double-page spreads, bento proportions. |
| Contextual typography | [`bringhurst-contextual-type`](skills/bringhurst-contextual-type/SKILL.md) | Family selection, real-text proof, script coverage, and A4 measure math. |

### Production, cloud, billing & security

| Pattern | Skill(s) | What changes here |
|---|---|---|
| Serverless cloud spine | [`google-cloud-run`](skills/google-cloud-run/SKILL.md) | $0 idle bill, scale-to-zero, Secret Manager, keyless Workload Identity Federation. |
| Real monetization | [`stripe-checkout-billing`](skills/stripe-checkout-billing/SKILL.md) | Hosted Checkout, Customer Portal, raw-body webhook signature verification. |
| Identity joined to billing | [`auth-entitlement`](skills/auth-entitlement/SKILL.md) | Entitlement is a server row written only by verified webhooks, never redirects. |
| 3 AM alerting budget | [`observability-budget`](skills/observability-budget/SKILL.md) | Write the wake list before installing tools; one channel, delete noisy rules. |
| Tested backups | [`restore-drill`](skills/restore-drill/SKILL.md) | Dated restore from the oldest acceptable backup with measured RTO. |
| Thai PDPA & GDPR privacy | [`data-protection-pdpa`](skills/data-protection-pdpa/SKILL.md) | Minimums for cameras, bots, and logins — delete obligations by design. |
| Free 7-layer AppSec | [`appsec-stack`](skills/appsec-stack/SKILL.md) · [`cso`](skills/cso/SKILL.md) | Gitleaks, Semgrep, Dependabot, Syft SBOM, auto-updates, DAST, exploit proof. |
| Mac 24/7 services | [`always-on-services`](skills/always-on-services/SKILL.md) | Supervised launchd jobs (server / tunnel / watchdog) + Cloudflare Tunnel. |
| REST APIs, caching & webhooks | [`api-design`](skills/api-design/SKILL.md) · [`caching-layers`](skills/caching-layers/SKILL.md) · [`webhooks-reliable`](skills/webhooks-reliable/SKILL.md) | Cursor pagination, idempotency keys, SWR, `timingSafeEqual`, exponential backoff. |
| Rate limits, DB & secrets | [`rate-limiting`](skills/rate-limiting/SKILL.md) · [`db-migrations`](skills/db-migrations/SKILL.md) · [`secrets-management`](skills/secrets-management/SKILL.md) | Per-user 429 + `Retry-After`, expand-and-contract migrations, rotate-first hygiene. |

### Data, geospatial, civic & human wisdom

| Pattern | Skill(s) | What changes here |
|---|---|---|
| Civic & public-data honesty | [`honest-envelope`](skills/honest-envelope/SKILL.md) · [`dual-write-resilience`](skills/dual-write-resilience/SKILL.md) | Every metric shows `{source, tier, age}` and degrades to static mirrors. |
| Phone-sized map layers | [`geospatial-core`](skills/geospatial-core/SKILL.md) | Source, CRS, tolerance manifest; static GeoJSON on CDN; `[lon, lat]` order. |
| Polite web scraping | [`deep-scraping`](skills/deep-scraping/SKILL.md) | Store raw before parsing; zero-row scrapes fail loudly instead of blanking UI. |
| Real-world sensors & bots | [`messaging-gateway`](skills/messaging-gateway/SKILL.md) · [`home-cctv-grid`](skills/home-cctv-grid/SKILL.md) · [`satellite-change-watch`](skills/satellite-change-watch/SKILL.md) | Cited Telegram/LINE bots, local RTSP/ONVIF grids, dated satellite stacks. |
| Free public APIs & datasets | [`public-api-integration`](skills/public-api-integration/SKILL.md) · [`free-apis.md`](reference/free-apis.md) · [`public-datasets.md`](reference/public-datasets.md) | Browser-to-data with zero keys, SWR caching, and CORS safety checks. |
| Pre-AI wisdom router | [`library-of-human-wisdom`](skills/library-of-human-wisdom/SKILL.md) | Routes 35+ book-derived `SKILL.md` files (Norman, Wada, Geertz, Kahneman, Thaler, Alexander, Maeda, Pinker, Graham, Kiyosaki). Index: [`reference/library/`](reference/library/). Art: [`assets/illustrations/`](assets/illustrations/). Source: [`nonscrape.nonarkara.org`](https://nonscrape.nonarkara.org). |

---

## Receipts, not vibes

Every rule here was paid for by a named incident:

| Failure that happened | Rule extracted |
|---|---|
| A live smart city map was replaced by an empty template | [`anti-regression`](skills/anti-regression/SKILL.md) |
| New HTML shipped while an edge CDN served stale JS | [`deploy-verification`](skills/deploy-verification/SKILL.md) |
| Two tunnels silently shared the wrong ingress config | [`always-on-services`](skills/always-on-services/SKILL.md) |
| A health check stayed green while ingestion died | [`wrong-green`](skills/wrong-green/SKILL.md) · [`honest-envelope`](skills/honest-envelope/SKILL.md) |
| Prompt rules named CLI hooks that were never installed | [`harness-hardening`](skills/harness-hardening/SKILL.md) |
| JSON middleware parsed before Stripe webhook check | [`stripe-checkout-billing`](skills/stripe-checkout-billing/SKILL.md) |
| Two files quoted the same free-tier limits backwards | [`agent-relay`](skills/agent-relay/SKILL.md) |
| Recursive Durable Object alarm billed US$10,811.41 (8 Oct 2026, @shmily7) | [`cf-runaway-cost`](skills/cf-runaway-cost/SKILL.md) |

Full write-ups: [`playbooks/06-war-stories.md`](playbooks/06-war-stories.md)
and [`playbooks/11-the-2026-steal-map.md`](playbooks/11-the-2026-steal-map.md).

---

## Running one complete Builder session

```text
Use $planning-discipline to define the scope, blast radius, and proof.
Implement with $karpathy-guidelines and preserve earned work with $anti-regression.
If the change is user-facing, verify it in a real browser with $browser-as-t.
If it changed layout, spacing, type, color, or motion, critique it with $see-and-revise.
Before closing, run $adversarial-review, then report with $result-honesty.
Finish with $ship-discipline: Commit, Push, Deploy, Test on the live URL.
Before a milestone, pass the Mama Rule and walk three personas with $human-walkthrough.
After a year of patches, reconstruct structure with $power-of-hindsight.
When picking up another agent's commits, run $agent-relay first.
When a brief is terse or compound, decode it with $prompt-like-dr-non first.
```

---

## Make it yours

```bash
scripts/make-it-mine.sh --name "Jane Doe" --handle janedoe \
  --practice "Studio Rain" --accent "#3b82f6" --repo my-vibe-stack --apply
```

Three tiers keep forks honest: **yours** (identity, tokens,
contracts — rewritten), **attribution** (`LICENSE`, `NOTICE.md`,
`CONTRIBUTORS.md` — never touched, verified intact), and
**inherited** (playbooks, lessons, named-opinion skills — kept
verbatim with an upstream banner). The author line is blanked
rather than renamed because a city and profession are claims,
not fields. Full details: [`FORK.md`](FORK.md).

---

## Other ways to install

<table>
<tr>
<td width="50%" valign="top">
<b>Codex &amp; ChatGPT Desktop</b><br><br>
<code>codex plugin marketplace add Nonarkara/dr-non-vibecoding-skills</code><br>
<code>codex plugin add dr-non-vibecoding-skills@dr-non</code>
</td>
<td width="50%" valign="top">
<b>Claude Code</b><br><br>
<code>/plugin marketplace add Nonarkara/dr-non-vibecoding-skills</code><br>
<code>/plugin install dr-non-vibecoding-skills@dr-non</code>
</td>
</tr>
</table>

### Antigravity, Gemini CLI, Cursor & manual setup

```bash
git clone https://github.com/Nonarkara/dr-non-vibecoding-skills.git

# Antigravity & shared Codex discovery
mkdir -p "$HOME/.gemini/antigravity/skills" "$HOME/.agents/skills"
cp -R dr-non-vibecoding-skills/skills/* "$HOME/.gemini/antigravity/skills/"
cp -R dr-non-vibecoding-skills/skills/* "$HOME/.agents/skills/"

# Claude Code
mkdir -p "$HOME/.claude/skills"
cp -R dr-non-vibecoding-skills/skills/* "$HOME/.claude/skills/"

# Gemini CLI (separate from Antigravity)
mkdir -p "$HOME/.gemini/skills"
cp -R dr-non-vibecoding-skills/skills/* "$HOME/.gemini/skills/"

# Cursor project-level skills
mkdir -p .cursor/skills && cp -R dr-non-vibecoding-skills/skills/* .cursor/skills/
```

### Obsidian Second Brain (optional memory hub)

Shared, local-first memory across coding agents: a Markdown
vault, the `obsidian-bridge` MCP, and a disposable SQLite
recall index ([`obsidian-mcp-forge`](skills/obsidian-mcp-forge/SKILL.md)
+ [`shared-memory-hub`](skills/shared-memory-hub/SKILL.md)).
Reconstruct kit: [`second-brain-os`](https://github.com/Nonarkara/second-brain-os).

```bash
# Local mcp.json only — never commit /Users/<name> paths.
#   command: node
#   args: ["<kit>/mcp/obsidian-bridge/index.js"]
#   env:  OBSIDIAN_VAULT=<vault>
#         OBSIDIAN_BRAIN_CLI=<kit>/mcp/obsidian-memory/brain.py
#
# Verify from the kit:
#   python3 mcp/obsidian-memory/brain.py eval --json    # target 20/20
#   node mcp/obsidian-bridge/smoke-test.mjs            # must pass
```

Recall before architecting, capture after verifying novel
fixes, and keep secrets out of the vault. Cull orphan bridges
by age; one machine acts as nightly writer.

---

## Playbooks

1. [How I actually code](playbooks/01-how-i-actually-code.md) — The daily solo-builder rhythm.
2. [The CLAUDE.md ladder](playbooks/02-the-claude-md-ladder.md) — Three tiers of persistent contracts.
3. [Ship to production daily](playbooks/03-ship-to-production-daily.md) — CPDT and why localhost never counts.
4. [Multi-agent and worktrees](playbooks/04-multi-agent-and-worktrees.md) — Parallel agents without merge disasters.
5. [Taking risk like Dr Non](playbooks/05-taking-risk-like-dr-non.md) — Calibrating blast radius vs speed.
6. [War stories](playbooks/06-war-stories.md) — The production failures behind the rules.
7. [Design at the speed of light](playbooks/07-design-at-the-speed-of-light.md) — Axiom Design Core under speed.
8. [The Mavis side](playbooks/08-the-mavis-side.md) — Deep refactors, routing, and tool economy.
9. [The Antigravity origin](playbooks/09-the-antigravity-origin.md) — Planning mode and dual-write resilience.
10. [The Cursor desk](playbooks/10-the-cursor-desk.md) — IDE flow and intent/mechanics split.
11. [The 2026 steal map](playbooks/11-the-2026-steal-map.md) — Techniques kept, bloat packs refused.
12. [The Codex workbench](playbooks/12-the-codex-workbench.md) — Cross-runtime portability and packaging.
13. [The digital twin](playbooks/13-the-digital-twin.md) — Satellites, cameras, feeds, and swarms.
14. [The relay](playbooks/14-the-relay.md) — Cold reads, verdicts, and the stop rule.
15. [How Dr Non prompts](playbooks/15-how-dr-non-prompts.md) — Short briefs powered by long contracts.
16. [The philosophical spine](playbooks/16-the-philosophical-spine.md) — Ethics, ontology, cyber-hygiene, off-grid rules.
17. [Security from source to edge](playbooks/17-security-from-source-to-edge.md) — Eight enforced boundaries, zero badge theatre.

---

## Core philosophy, license & contributing

<table>
<tr>
<td width="50%" valign="top">
<b>1. Fork the method, not secrets.</b> Copy contracts, deploy
scripts, and honest envelopes. Never commit keys, tokens,
private vaults, or internal hosts.<br><br>
<b>2. One Mac as anchor.</b> If you cannot run and understand
it on one machine you own, you are overcomplicating it.<br><br>
<b>3. No black-box metrics.</b> Every displayed number carries
<code>{source, tier, age}</code>.
</td>
<td width="50%" valign="top">
<b>4. Multilingual by default.</b> Serve Thai, English, and
global readers with equivalent clarity — never hide gaps.<br><br>
<b>5. Ethical civic utility.</b> Built for public awareness,
open data, and independent businesses — never dark patterns,
spam, covert surveillance, or spoofed warnings.<br><br>
<i>Move taste out of your head into something an agent can
execute identically every time, without you in the room.</i>
</td>
</tr>
</table>

Licensed under the [MIT License](LICENSE). Copyright © 2026
**Non Arkaraprasertkul / Axiom X Co., Ltd.** `karpathy-guidelines`
retains upstream MIT credit ([`NOTICE.md`](NOTICE.md)).
Human and AI collaborators are credited in
[`CONTRIBUTORS.md`](CONTRIBUTORS.md).

Pull requests against `main` follow
[`CONTRIBUTING.md`](CONTRIBUTING.md): ship in production
first, cite the incident that proved the rule, include zero
secrets or invented metrics, and keep the plain civic voice.
