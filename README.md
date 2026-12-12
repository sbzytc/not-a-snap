# not-a-snap

*Is it really just a snap? Time for the reveal.*

**Security scanners tell you if a skill is malicious. This tells you if you'll regret it.**

`not-a-snap` is a skill for Claude (and other agents that read `SKILL.md`). Point it at any skill, plugin or MCP tool — a GitHub link, a folder, or a pasted `SKILL.md` — and it reads every file **without running anything**, then tells you in plain language:

1. **Does it do what it promises?**
2. **What does it really need from you?** Accounts, a logged-in browser, API keys, paid plans, installs.
3. **What are the consequences, and can you undo them?** Your accounts, your computer, your money, your data.

…and ends with a clear recommendation: **install it**, **install it if…**, or **don't install it**.

[العربية ↓](#بالعربي)

---

## Why this exists

On social media, a new skill shows up every day looking like Thanos's finger snap: install it, and everything just works.

Then you install it, and the surprises start: accounts to open, a browser that must stay logged in, keys, subscriptions, steps that were nowhere in the post. Sometimes worse: I installed a skill that pulls data from social media, and shortly after, **my X account was locked** for "suspicious activity".

Some people do test skills and tell you whether they live up to their claims. But there's no guarantee anyone has tested the skill you like right now and want to install.

**`not-a-snap` tests it for you** — before you install.

## What you get

A short answer you can read in under a minute:

> **🟡 Usable, with conditions — but not "drop a recording, get notes".**
> Local copy · read only, nothing was run
>
> **The catch:**
> 1. Meeting audio is uploaded to a third-party transcription service, which keeps it for 30 days by default *(docs/privacy.md, lines 3–5)*
> 2. Two paid API keys, both billed per use — not mentioned in the description *(docs/setup.md, lines 11–18)*
> 3. "Auto mode" installs a background service that starts at every login *(scripts/install_watcher.sh)*
>
> Plus 3 more points: speaker labels · unused template · leftovers after uninstall
>
> **What it does well:** honest about where data goes, once you find the right file.
> **Not covered:** security — use a scanner such as Snyk Agent Scan or ESET AI Skills Checker.
>
> **My recommendation:** install it if your company allows sending meeting audio to an outside service; before you do, skip auto mode and try it on a recording with nothing sensitive.

*(Example from one of the test cases — a fictional skill written for testing.)*

Ask for more and you get the full report: every finding, with the file and line or the official policy link behind it, and a confidence mark (🟢 confirmed · 🟡 likely · ⚪ couldn't verify).

## How it works

- **Read, never run.** It never executes a script, installer or command from the skill it checks.
- **Reads every file**, not just `SKILL.md` — the real requirements usually hide in `docs/` and `scripts/`.
- **Checks the current official rules** of each service the skill touches (automation, scraping, third-party access) — never from memory.
- **Every finding has evidence**: a file and line, or an official link.
- **Fair**: it also says what the skill does well.
- **Tells you the expected token use first**, and asks before checking a large skill. (It never estimates cost in money.)

## What it is *not*

**Not a security scanner.** It doesn't look for malware, credential theft or prompt injection, and it will never call a skill "safe" or "malicious". Dedicated tools do that well — use one of them alongside this. `not-a-snap` covers what they don't: a skill can pass every security scan and still cost you your account.

## Install

**Claude Code:** copy the `not-a-snap` folder into your skills folder:

```bash
git clone https://github.com/sbzytc/not-a-snap.git
cp -r not-a-snap/not-a-snap ~/.claude/skills/
```

**Claude apps:** add the `not-a-snap` folder as a skill wherever you manage your skills (zip the folder if a file is required).

## Use

Just ask, in any language:

- "Check this skill before I install it: https://github.com/…"
- "Someone sent me this skill — is it worth installing?"
- "Why does this skill want my browser to stay logged in?"

## Tests

The skill was built test-first. `not-a-snap/evals/` holds four cases, each with the expected verdict:

| Case | Expected | What it tests |
|---|---|---|
| A fictional social-media reader | 🔴 | Account risk, login copied from your browser, a warning that exists only in the README |
| A real, official Anthropic skill with "Slack" in its name | 🟢 | No false alarms — the platform's name alone proves nothing |
| A fictional "lead finder" | 🔴 | Hidden requirements buried outside `SKILL.md` |
| A fictional "meeting notes" skill | 🟡 | Hidden costs, data sharing, background service, leftovers |

Each run was done by an independent agent that never saw the expected answers (kept in `answer-keys/`, outside the skill folder). With Claude Code you can rerun them:

```bash
cd not-a-snap
claude plugin eval . --allow-tools Write,Edit,Bash --scaffold
```

These are real, billed model runs.

## "I'll just try it myself"

You should — some things only show up when you run it. `not-a-snap` doesn't replace trying; it makes the try safer and cheaper:

- **Whether to try at all** — some skills aren't worth the setup, or the risk.
- **How to try safely** — e.g. with a secondary account, without auto mode, on data that isn't sensitive.
- **What to watch for** — the hidden costs, logins and leftovers you'd otherwise discover the hard way.

Trying blind is how accounts get locked. Trying with your eyes open is the point.

## Limits

- It reads what's there. Code downloaded at install time, or deliberately hidden, is marked ⚪ *couldn't verify*.
- Its verdict is true for the version it checked. Skills change — check again after updates.
- Token estimates are rough and come from a handful of test runs.

---

<a id="بالعربي"></a>

## بالعربي

**not-a-snap** — *هل هي فعلًا بسهولة فرقعة الأصبع؟ خلّينا نشوف ونتطمّن.*

**الفاحصات الأمنية تقول لك إذا الـ skill خبيثة. هالـ skill تقول لك إذا بتندم.**

### ليش سويناها؟

في السوشيال ميديا، كل يوم skill جديدة تنعرض وكأنها فرقعة أصبع ثانوس: ركّبها، وكل شي بيشتغل معك بسهولة وسرعة.

تركّبها، وتنصدم: حسابات لازم تفتحها، ومتصفح لازم يظل مسجّل دخول، ومفاتيح، واشتراكات، وخطوات ما كانت باينة في الإعلان. وأحيانًا أسوأ: أنا ركّبت skill تسحب بيانات من السوشيال ميديا، وبعدها بفترة قصيرة **انقفل حسابي في X** بسبب "نشاط مشبوه".

في ناس تجرّب الـ skills وتراجعها، وتقول لك إذا كانت فعلًا مثل ما تدّعي أو لا. بس ما تضمن تلقى أحد جرّب الـ skill اللي عجبتك أنت الحين وحاب تحمّلها.

**هالـ skill تجرّبها عنك**، يعني تقرأ كل ملفاتها بدون ما تشغّل منها شي، وتقول لك قبل ما تركّب: وش الوعد، ووش الواقع، ووش أنصحك.

### وش تسوي؟

- تقرأ كل ملفات الـ skill **بدون ما تشغّل أي شي**.
- تقول لك: هل تسوي اللي توعد فيه؟ وش تحتاج منك فعلًا؟ ووش العواقب على حساباتك وجهازك وفلوسك وبياناتك؟
- تعطيك حكم: 🟢 تطابق وعدها · 🟡 تمشي بشروط · 🔴 لا تستخدمها مع حساباتك المهمة.
- وتختم بتوصية واضحة: ركّبها، أو ركّبها بشرط، أو لا تركّبها.
- **مو فاحص أمني:** للأمان استخدم أداة مخصصة، مثل Snyk Agent Scan أو ESET AI Skills Checker.

### "طيب أجربها بنفسي وخلاص"

جرّبها، لأن فيه أشياء ما تبان إلا بالتجربة. بس `not-a-snap` ما تغني عن التجربة، هي تخليها **أأمن وأرخص**:

- **هل تستاهل تجربها أصلًا؟** بعض الـ skills ما تستاهل التعب أو المخاطرة.
- **كيف تجربها بأمان؟** مثلًا بحساب ثاني، أو بدون الوضع التلقائي، أو على بيانات مو حساسة.
- **وش تنتبه له؟** التكاليف والدخولات والبقايا اللي كنت بتكتشفها بالطريقة الصعبة.

التجربة وأنت ما تدري هي اللي تقفل الحسابات. والتجربة وأنت فاتح عيونك هي الفكرة كلها.

### الاستخدام

اكتب لـ Claude بأي لغة: "افحص لي هالـ skill قبل ما أركّبها" وحط الرابط.
