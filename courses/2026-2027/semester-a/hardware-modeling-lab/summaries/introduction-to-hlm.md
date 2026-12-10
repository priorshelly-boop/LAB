# סיכום: Introduction to HLM (מידול חומרה בשפה עילית ב-C)

**מקורות:**
- `raw/lectures/Introduction to HLM.pdf`, שקפים 1–68. מספרי השקפים מצוינים בכל סעיף.
- `raw/labs/lab1/LAB1 task.pdf` וקבצי התבנית ב-`raw/labs/lab1/pre-report-task/`, בחלק של מעבדה 1.

**איך לקרוא:** מה שמסומן **[מקור]** כתוב במצגת או בקבצי הקורס. מה שמסומן **[השלמה]** הוא הסבר, הסקה או תרגיל שלי, ולא מופיע במקור. אחרי הפרקים שעוסקים בקוד יש תרגילי כתיבת קוד קצרים. כל שאלה עומדת בשורה משלה, והפרטים שלה (שמות, רוחבים וערכים) מופיעים בבלוק שמתחתיה. התרגילים חוזרים על אותה תבנית בכוונה, כדי שהכתיבה תהפוך לאוטומטית. הפתרונות נמצאים בסוף המסמך.

> חשוב לדעת: חלק מהקוד בשקפים (דוגמאות 36, 50–54, 63–64) מופיע במקור רק כקישור חיצוני, ולכן הקוד שלו לא נמצא כאן.

---

## תוכן

1. [מה זה HLM](#1-מה-זה-hlm)
2. [מ-C לחומרה: מיפוי המבנים](#2-מ-c-לחומרה-מיפוי-המבנים)
3. [אופרטורים ביטיים, לוגיים והשוואה](#3-אופרטורים-ביטיים-לוגיים-והשוואה)
4. [האובייקט logicX](#4-האובייקט-logicx)
5. [השמה חלקית: לשנות ביטים בודדים](#5-השמה-חלקית-לשנות-ביטים-בודדים)
6. [מוסכמות שמות](#6-מוסכמות-שמות)
7. [צירופי מול סדרתי](#7-צירופי-מול-סדרתי)
8. [היררכיית תכנון וסגנונות מידול](#8-היררכיית-תכנון-וסגנונות-מידול)
9. [Testbench וסימולציה](#9-testbench-וסימולציה)
10. [מידול סדרתי: Latch ו-DFF](#10-מידול-סדרתי-latch-ו-dff)
11. [מכונות מצבים (FSM)](#11-מכונות-מצבים-fsm)
12. [זיכרון: RAM ו-ROM](#12-זיכרון-ram-ו-rom)
13. [הכוונה לפרויקט מעבדה 1 (ALU)](#13-הכוונה-לפרויקט-מעבדה-1-alu)
14. [פתרונות](#14-פתרונות)

---

## 1. מה זה HLM

**[מקור, שקפים 2–3]**

**מידול חומרה ברמה גבוהה** (High-Level Hardware Modeling) הוא בניית תיאור מופשט של מערכת אלקטרונית לפני שמממשים אותה ברמה נמוכה (שערים, RTL). כשמעלים את רמת ההפשטה אפשר:
- לחקות ולהעריך ארכיטקטורות שונות,
- לוודא שהמערכת ישימה ושההתנהגות שלה נכונה,
- לעבוד על חומרה ותוכנה במקביל (HW/SW Co-Design) כבר בשלב מוקדם.

ארבעה מושגים שחשוב להבדיל ביניהם:

| מושג | מה זה |
|---|---|
| **TLM** (Transaction-Level Modeling) | טכניקת מידול בתוך SystemC שמתמקדת בתקשורת בין מודולים, ולא באותות ברמת הפין. |
| **HLM** (High-Level HW Modeling) | שימוש ב-C או C++ כדי לתאר מערכת דיגיטלית ברמה גבוהה, לסמלץ ולאמת אותה, ואחר כך להשתמש בה כ-**golden model** שבודק תכנון RTL. **זה מה שעושים בקורס.** |
| **HLS** (High-Level Synthesis) | המרה אוטומטית של קוד C/C++ התנהגותי ל-RTL. |
| **HIL** (Hardware-in-the-Loop) | בקר אמיתי (חומרה) שעובד מול סימולציה וירטואלית, שלרוב כתובה ב-C/C++. |

**[השלמה]** **golden model** הוא מודל שסומכים עליו שהוא נכון. מריצים אותו ואת המודל שלך על אותם קלטים ומשווים את הפלט שורה אחר שורה. במעבדה 1 מקבלים שני golden models מוכנים, וזה בדיוק השימוש הזה.

---

## 2. מ-C לחומרה: מיפוי המבנים

**[מקור, שקף 4]**

| מבנה ב-HLM (C) | רכיב ב-RTL |
|---|---|
| פונקציות | מודולים |
| ארגומנטים | פורטים של קלט/פלט |
| אופרטורים | יחידות פונקציונליות |
| משתנים סקלריים | חוטים (wires) או רגיסטרים |
| מערכים | זיכרונות |
| בקרת זרימה (if, switch, לולאות) | לוגיקת בקרה |

**[השלמה]** המשמעות המעשית: כל מודול חומרה הוא פונקציה, וכל פורט הוא ארגומנט. ארגומנטי קלט מסומנים `const` (קוראים מהם בלבד), וארגומנטי פלט הם מצביעים שהפונקציה כותבת אליהם.

### תרגילי קוד 2: חתימות של מודולים
בכל תרגיל כותבים רק את החתימה של הפונקציה, בלי הגוף. הפרטים של המודול מופיעים בבלוק שמתחת לשאלה.

**2.1.** כתבי חתימה למודול AND של ביט אחד.

```text
name: and2    inputs: a_i, b_i (1 bit)    output: y_o (1 bit)
```

**2.2.** כתבי חתימה למודול OR של ביט אחד.

```text
name: or2     inputs: a_i, b_i (1 bit)    output: y_o (1 bit)
```

**2.3.** כתבי חתימה למודול XOR של ביט אחד.

```text
name: xor2    inputs: a_i, b_i (1 bit)    output: y_o (1 bit)
```

**2.4.** כתבי חתימה למודול NOT של ביט אחד.

```text
name: not1    input: a_i (1 bit)          output: y_o (1 bit)
```

**2.5.** כתבי חתימה למחבר של 8 ביט.

```text
name: adder8  inputs: a_i, b_i (8 bit)    output: sum_o (9 bit)
```

**2.6.** כתבי חתימה למחסר של 16 ביט.

```text
name: sub16   inputs: a_i, b_i (16 bit)   output: dif_o (17 bit)
```

**2.7.** כתבי חתימה ל-MUX של 2 כניסות.

```text
name: mux2    inputs: a_i, b_i (8 bit), s_i (1 bit)    output: y_o (8 bit)
```

**2.8.** כתבי חתימה ל-MUX של 4 כניסות.

```text
name: mux4    inputs: a_i, b_i, c_i, d_i (8 bit), s0_i, s1_i (1 bit)    output: y_o (8 bit)
```

---

## 3. אופרטורים ביטיים, לוגיים והשוואה

**[מקור, שקפים 5–6]**

**אופרטורים ביטיים** פועלים על כל ביט בנפרד:

| אופרטור | דוגמה | פעולה |
|---|---|---|
| `&` | `A & B` | AND בין ביטים באותו מיקום |
| `\|` | `A \| B` | OR בין ביטים באותו מיקום |
| `^` | `A ^ B` | XOR בין ביטים באותו מיקום |
| `~` | `~A` | NOT על כל ביט (אופרטור אונרי) |
| `<<` | `A << n` | הזזה שמאלה של A ב-n ביטים |
| `>>` | `A >> n` | הזזה ימינה של A ב-n ביטים |

**אופרטורים לוגיים והשוואה** פועלים על הביטוי כולו:
`&&`, `||`, `!`, `==`, `!=`, `>`, `<`, `>=`, `<=`.

שני כללים מהשקף:
1. כל ביטוי נחשב FALSE אם הוא 0, ו-TRUE אם הוא כל ערך אחר.
2. אופרטור לוגי או השוואה מחזיר **0 או 1 בלבד**.

**[השלמה] הטעות הכי נפוצה:** `~` מול `!`.
- `~0b0101` (ב-4 ביטים) הוא `0b1010`.
- `!0b0101` הוא `0`, כי הביטוי כולו שונה מאפס.

אותו דבר עם `&` מול `&&`: `0b0100 & 0b0010 = 0`, אבל `0b0100 && 0b0010 = 1`.

---

## 4. האובייקט logicX

**[מקור, שקפים 7–9]**

`logicX` הוא הטיפוס שמייצג **אות** (signal) ברוחב X ביטים. אות מייצג חיבור במעגל: הוא מעביר ערכים פנימה והחוצה מהמודול, ובין יחידות פנימיות.
- כל הפורטים של מודול הם אותות.
- אי אפשר לחבר ישירות פורט של מודול אחד לפורט של מודול אחר. מחברים דרך **אות ביניים**, שהוא משתנה מקומי שרק הארכיטקטורה שמכילה אותו רואה.

ההגדרה:

```c
typedef struct logicX {
    uint32_t sig  : X;   // הערך הנוכחי של האות
    uint32_t prev : X;   // הערך הקודם, לפני אירוע שעון (רק במעגלים סינכרוניים)
} logicX;
```

- `sig` הוא הערך הנוכחי.
- `prev` משמש **רק** במידול סינכרוני, ושומר את הערך מלפני אירוע השעון.

שימוש:

```c
logic8 z;        // הצהרה: אות z ברוחב 8 ביטים
z.sig = 0xFE;    // השמה
```

**[מקור, `lib/logic_type.h` בתבנית של מעבדה 1]** הקובץ מגדיר `logic1` עד `logic33` ועוד. הטיפוס הבסיסי משתנה לפי הרוחב: `logic1` בנוי על `uint8_t`, `logic16` על `uint16_t`, `logic17` ו-`logic32` על `uint32_t`, ו-`logic33` על `uint64_t`. יש גם פונקציות עזר: `logicX_rst(ptr)` מאפסת את `sig` ואת `prev`, ו-`logicX_sync(ptr)` מבצעת `prev = sig`. הקובץ מגדיר גם `BIT0` עד `BIT31`, למשל `BIT5 = 0b100000`.

**[השלמה] נקודה קריטית:** `sig` הוא **bit-field**. כשמציבים בו ערך רחב מדי, C חותך אוטומטית את הביטים העליונים (מודולו $2^X$). למשל:

```c
logic8 z;
z.sig = 0x1FE;   // z.sig == 0xFE, ביט 8 נזרק
```

זה שימושי (ככה ALU של n ביטים "זורק" אוטומטית מה שמעבר ל-n), וגם מסוכן (אם רצית לשמור את ביט ה-carry, הוא נעלם בשקט). זה חשוב מאוד במעבדה 1.

**[מקור, שקף 9] `generic.h`** מרכז את כל הקבועים הגנריים: רוחבי אותות, טיפוסים, מסכות וקודי בחירה. למשל:

```c
#define TOP_TYPE    logic32
#define TOP_WIDTH   32
#define SHIFT_MASK  0x1F
#define TOP_SEL_TYPE logic2
#define COMB1_SEL   0
#define SEL_MASK    3
```

ככה משנים את רוחב כל המערכת במקום אחד.

### תרגילי קוד 4: הצהרה והשמה
בכל תרגיל מצהירים על אות אחד ומציבים בו ערך. רק הרוחב והערך משתנים.

**4.1.** הצהירי על אות והציבי בו ערך.

```text
name: a    width: 1     value: 1
```

**4.2.** הצהירי על אות והציבי בו ערך.

```text
name: b    width: 4     value: 0b1010
```

**4.3.** הצהירי על אות והציבי בו ערך.

```text
name: c    width: 5     value: 0b10110
```

**4.4.** הצהירי על אות והציבי בו ערך.

```text
name: d    width: 8     value: 0x3C
```

**4.5.** הצהירי על אות והציבי בו ערך.

```text
name: e    width: 16    value: 0xBEEF
```

**4.6.** הצהירי על אות והציבי בו ערך.

```text
name: f    width: 32    value: 0x12345678
```

**4.7.** כתבי שלוש הגדרות: טיפוס, רוחב ומסכה.

```text
MY_TYPE, MY_WIDTH, MY_MASK    width: 8
```

**4.8.** אותו דבר לרוחב אחר.

```text
MY_TYPE, MY_WIDTH, MY_MASK    width: 16
```

**4.9.** אותו דבר לרוחב אחר.

```text
MY_TYPE, MY_WIDTH, MY_MASK    width: 32
```

---

## 5. השמה חלקית: לשנות ביטים בודדים

**[מקור, שקפים 10–11]** הדוגמה מהשקף, צעד אחר צעד:

```c
x.sig = 0b1;
y.sig = 0b1010;
z.sig = 0x94;           // z = 0b10010100
p.sig = 0xAF760CA7;

y.sig |= BIT2;          // y(2)='1'             -> y = 0b1110
y.sig &= ~BIT3;         // y(3)='0'             -> y = 0b0110
y.sig ^= BIT0;          // y(0)=not(y(0))       -> y = 0b0111

z.sig &= ~0b111100;     // z(5:2)="0000"        -> z = 0b10000000
z.sig |=  0b111100;     // z(5:2)="1111"        -> z = 0b10111100
z.sig = (z.sig & ~0b111100) | (BIT5 | BIT3);  // z(5:2)="1010" -> z = 0b10101000 = 0xA8

p.sig = (p.sig & 0xFFFFF00F) | (z.sig << 4);  // p(11:4)=z(7:0) -> p = 0xAF760A87
z.sig = (p.sig >> 4) & 0xFF;                  // z(7:0)=p(11:4) -> z = 0xA8
```

**[השלמה] ארבע תבניות שכדאי לשנן:**

| פעולה | תבנית |
|---|---|
| להדליק ביט k | `v |= (1 << k);` |
| לכבות ביט k | `v &= ~(1 << k);` |
| להפוך ביט k | `v ^= (1 << k);` |
| לקרוא ביט k | `(v >> k) & 1` |
| לקרוא שדה `[h:l]` | `(v >> l) & ((1 << (h-l+1)) - 1)` |
| לכתוב שדה `[h:l] = f` | `v = (v & ~(MASK << l)) | ((f & MASK) << l);` |

### תרגילי קוד 5: שינוי וקריאה של ביטים
בכל התרגילים יש אות של 8 ביט:

```c
logic8 v;
```

כותבים שורת קוד אחת לכל תרגיל.

**5.1.** הדליקי ביט אחד.

```text
bit: 0
```

**5.2.** הדליקי ביט אחד.

```text
bit: 2
```

**5.3.** הדליקי ביט אחד.

```text
bit: 6
```

**5.4.** כבי ביט אחד.

```text
bit: 1
```

**5.5.** כבי ביט אחד.

```text
bit: 4
```

**5.6.** כבי ביט אחד.

```text
bit: 7
```

**5.7.** הפכי ביט אחד.

```text
bit: 0
```

**5.8.** הפכי ביט אחד.

```text
bit: 5
```

**5.9.** הפכי ארבעה ביטים בבת אחת.

```text
bits: 7..4
```

**5.10.** קראי ביט אחד לתוך אות של ביט אחד.

```text
read: v bit 7    into: logic1 b
```

**5.11.** אותו דבר עם ביט אחר.

```text
read: v bit 3    into: logic1 b
```

**5.12.** קראי שדה של 4 ביטים.

```text
read: v[7:4]     into: logic4 h
```

**5.13.** אותו דבר עם השדה התחתון.

```text
read: v[3:0]     into: logic4 l
```

**5.14.** כתבי ערך לשדה, בלי לשנות את שאר הביטים.

```text
write: v[3:0] = 0b0101
```

**5.15.** אותו דבר עם השדה העליון.

```text
write: v[7:4] = 0b0101
```

**5.16.** אותו דבר עם שדה של 2 ביטים.

```text
write: v[7:6] = 0b01
```

בתרגילים הבאים יש שני אותות:

```c
logic32 p;
logic8  q;
```

**5.17.** כתבי את q לתוך שדה של p.

```text
write: p[15:8] = q
```

**5.18.** אותו דבר עם שדה אחר.

```text
write: p[23:16] = q
```

**5.19.** קראי שדה של p לתוך q.

```text
read: p[15:8]    into: q
```

**5.20.** אותו דבר עם שדה אחר.

```text
read: p[31:24]   into: q
```

---

## 6. מוסכמות שמות

**[מקור, שקפים 14–16]**

| סיומת | משמעות | דוגמה |
|---|---|---|
| `_i` | פורט קלט | `a_i` |
| `_o` | פורט פלט | `res_o` |
| `_w` | אות פנימי שהוא חוט, חיבור בלבד | `sum_w` |
| `_q` | יציאה סינכרונית של רגיסטר (המצב הנוכחי) | `state_q` |
| `_l` | יציאה של latch (אסינכרונית) | `y_l` |
| `_r` | כניסה צירופית לרגיסטר (לוגיקת המצב הבא) | `state_r` |
| `_v` | משתנה לחישוב ביניים | `tmp_v` |

למה משתמשים בהן:
- **מונעות התנגשות שמות.** אות לפני flip-flop ואחריו מייצגים אותו דבר לוגי בזמנים שונים, והסיומת מבדילה ביניהם (`cnt_r` לעומת `cnt_q`).
- **קריאות.** רואים מיד מה עבר דרך רגיסטר ומה צירופי טהור.

---

## 7. צירופי מול סדרתי

**[מקור, שקפים 12–13]**
- **צירופי (combinational):** הפלט הוא פונקציה טהורה של הקלט **הנוכחי** בלבד. אין זיכרון ואין משוב.
- **סדרתי (sequential):** הפלט תלוי בקלט הנוכחי ובקלטים הקודמים. הזיכרון בנוי מ-DFF שמחובר ללוגיקה צירופית דרך לולאת משוב. המידע זורם בצורה טורית ומופעל על ידי השעון. יש `clk` ו-`rst`.

**[השלמה]** ב-C ההבדל הזה מתבטא כך: מודול צירופי **לא** מכיל משתנה `static`, ומודול סדרתי **כן** מכיל (ראו פרק 10).

---

## 8. היררכיית תכנון וסגנונות מידול

### 8.1 היררכיה
**[מקור, שקפים 18–20]**
- **Bottom-Up:** בונים ישויות גדולות מתת-ישויות קטנות, ומשתמשים בהן בשכבה מעל, עד לישות העליונה.
- **Top-Down:** מגדירים את הישות העליונה, מזהים אילו תת-ישויות צריך, ומפרקים עוד עד לישויות עלה שאי אפשר לפרק.
- **Mixed:** שילוב של השניים.

### 8.2 ארבעה סגנונות מידול
**[מקור, שקפים 21–31]** Dataflow, Behavioral, Structural ו-Mixed.

#### Dataflow
מתמקד באיך הנתונים זורמים ומשתנים דרך השערים והרגיסטרים, בעזרת **משוואות בוליאניות או השמות**, בלי למפות שערים בודדים.

**[מקור, שקף 23] MUX 4:1 ב-dataflow:**

```c
void mux(
  //Input
  const logic8* a_i,
  const logic8* b_i,
  const logic8* c_i,
  const logic8* d_i,
  const logic1* s0_i,
  const logic1* s1_i,
  //Output
  logic8*       y_o
)
{
  logic8 s0_w, s1_w;

  s0_w.sig = s0_i->sig ? 0xFF : 0x00;   // מרחיבים את ביט הבחירה ל-8 ביטים
  s1_w.sig = s1_i->sig ? 0xFF : 0x00;

  y_o->sig = (a_i->sig & ~s1_w.sig & ~s0_w.sig) |
             (b_i->sig & ~s1_w.sig &  s0_w.sig) |
             (c_i->sig &  s1_w.sig & ~s0_w.sig) |
             (d_i->sig &  s1_w.sig &  s0_w.sig);
}
```

**[השלמה]** הטריק: `s0_w` הוא 8 העתקים של ביט הבחירה. ככה `a & ~s1 & ~s0` הוא AND של כל אחד מ-8 הביטים של `a` עם התנאי. זה בדיוק השער בשרטוט: AND לכל כניסה ו-OR בסוף.

#### Behavioral
מתאר את **הפונקציונליות** ברמה גבוהה, כלומר איך הפלט מגיב לשינוי בקלט, בעזרת לולאות, תנאים ומשתנים, בלי לפרט שערים.

**[מקור, שקף 26] גרסה 1, if/else:**

```c
{
  logic8 y_w;

  if (!s1_i->sig && !s0_i->sig)
    y_w.sig = a_i->sig;
  else if (!s1_i->sig && s0_i->sig)
    y_w.sig = b_i->sig;
  else if (s1_i->sig && !s0_i->sig)
    y_w.sig = c_i->sig;
  else if (s1_i->sig && s0_i->sig)
    y_w.sig = d_i->sig;
  else          // לכיסוי מלא של כל הצירופים
    y_w.sig = 0;

  y_o->sig = y_w.sig;
}
```

**[מקור, שקף 27] גרסה 2, switch:**

```c
{
  logic8 y_w;

  switch (s1_i->sig << 1 | s0_i->sig) {
    case 0b00: y_w.sig = a_i->sig; break;
    case 0b01: y_w.sig = b_i->sig; break;
    case 0b10: y_w.sig = c_i->sig; break;
    case 0b11: y_w.sig = d_i->sig; break;
    default:   y_w.sig = 0;        // לכיסוי מלא
  }

  y_o->sig = y_w.sig;
}
```

בשקף מצוירת שרשרת של MUXים בינאריים (Expression_1 עד 3). זה מה ששרשרת `if/else if` הופכת אליו בחומרה: יש לה עדיפות.

**[השלמה]** שימי לב לדפוס: מחשבים לתוך חוט מקומי `y_w`, ורק בסוף כותבים ל-`y_o`. ה-`else` וה-`default` נמצאים שם כדי שלכל צירוף קלט יהיה פלט מוגדר, כמו בחומרה.

#### Structural
**[מקור, שקפים 31–32]**
- המודול העליון מחבר את כל תת-המודולים על ידי **קריאה לפונקציות שלהם**.
- מומלץ לכתוב כל מודול בקובץ נפרד בשם `module_name.c`.
- קוד HLM רץ **לפי הסדר** (בלי threads), ולכן צריך לחשוב על סדר זרימת המידע בכל מחזור סימולציה. בדוגמה מהשקף סדר הקריאות הוא:
  `top → mid_a → bottom_a → mid_b → bottom_a → bottom_b`.

```c
void bottom_a() { /* body */ }
void bottom_b() { /* body */ }
void mid_a()    { bottom_a(); }
void mid_b()    { bottom_a(); bottom_b(); }
void top()      { mid_a(); mid_b(); }
```

**[השלמה]** מכיוון שהקוד רץ לפי הסדר, **מודול שצורך אות חייב להיקרא אחרי המודול שמייצר אותו.** אם קוראים ל-B לפני A, אז B קורא ערך ישן של החוט. זו טעות שקשה למצוא.

**[מקור, שקף 36]** דוגמה מבנית: `X[n-1:0]` ו-`Y[n-1:0]` נכנסים ל-`comb1`, `comb2` ו-`comb3`, ו-MUX עם `SEL[1:0]` בוחר איזו תוצאה יוצאת ל-`RES[n-1:0]`. זה המבנה של מעבדה 1 בקטן.

#### Mixed
שילוב של כמה סגנונות באותו מודול. **[השלמה]** למשל, top מבני שקורא לתת-מודולים, ומחשב את הדגלים במשוואות dataflow.

### תרגילי קוד 8: כתיבת מודולים
בתרגילים 8.1 עד 8.4 כותבים את אותו MUX בארבע דרכים. החתימה זהה בכולם:

```c
void mux2(const logic8* a_i, const logic8* b_i, const logic1* s_i, logic8* y_o)
```

**8.1.** כתבי את הגוף בסגנון dataflow, עם הרחבה של s למסכה.

**8.2.** כתבי את הגוף עם if ו-else.

**8.3.** כתבי את הגוף עם switch.

**8.4.** כתבי את הגוף בשורה אחת, עם האופרטור `? :`.

בתרגילים 8.5 ו-8.6 כותבים מפענח. החתימה:

```c
void dec2to4(const logic2* a_i, logic4* y_o)
```

**8.5.** כתבי את הגוף עם switch.

**8.6.** כתבי את הגוף בשורה אחת, עם הזזה.

בתרגילים 8.7 עד 8.12 כותבים את אותה תבנית בדיוק, ורק האופרטור משתנה. כתבי פונקציה שלמה לכל אחד.

**8.7.**

```text
name: and8     out = a AND b
```

**8.8.**

```text
name: or8      out = a OR b
```

**8.9.**

```text
name: xor8     out = a XOR b
```

**8.10.**

```text
name: nand8    out = NOT(a AND b)
```

**8.11.**

```text
name: nor8     out = NOT(a OR b)
```

**8.12.**

```text
name: not8     out = NOT a    (one input only)
```

**8.13.** כתבי מחבר ששומר את ה-carry.

```text
name: adder8   inputs: 8 bit   output: logic9 sum_o
```

**8.14.** כתבי מחסר באותה צורה.

```text
name: sub8     inputs: 8 bit   output: logic9 dif_o
```

**8.15.** כתבי מודול top מבני, שקורא לארבעה מודולים ובוחר ביניהם. השתמשי בחוטים עם הסיומת _w.

```text
name:    alu_mini
inputs:  x_i, y_i (8 bit), sel_i (2 bit)
output:  res_o (8 bit)
sel_i:   0 = and8, 1 = or8, 2 = xor8, 3 = adder8
```

---

## 9. Testbench וסימולציה

**[מקור, שקפים 38–39]**
- **ver1:** `tb.c` (מחולל בדיקות) שולח **stimulus** ל-`top.c` (המערכת), מקבל **response** וכותב קובץ פלט. ה-tb הוא קוד C לאימות וסימולציה, ו-top הוא קוד מידול החומרה.
- **ver2:** כמו ver1, ובנוסף `sig_gen.c` (מחולל אותות פנימיים) ו-`data_gen.c` (נתוני קלט ופלט) שמזינים את ה-tb.

**[מקור, שקפים 40–41] ששת החלקים שהמשתמש כותב ב-`tb.c`:**
1. **הצהרת אותות:** `TOP_TYPE x_i, y_i; TOP_SEL_TYPE sel_i; TOP_TYPE res_o;`
2. **שמות האותות** במערך `tb_signame`, **לפי סדר הסימולציה**.
3. **רוחב ופורמט הדפסה** לכל אות במערך `tb_sig`, באותו סדר: `{0, TOP_WIDTH, HEX_FORMAT}`.
4. **לולאת הסימולציה הראשית** (`for` על `TRUTHTABLE_LINES`), שבה מציבים קלטים.
5. **קריאה למודול העליון**, כלומר `top(&x_i, &y_i, &sel_i, &res_o);`.
6. **העתקת הערכים** של מחזור הסימולציה ל-`tb_sig[k++][0]`, באותו סדר, ואז `sim_circuit_io_list(...)` שכותבת שורה לקובץ ה-list.

**[מקור, `lib/sim.h`]** הפורמטים הם `BIN_FORMAT 1`, `DEC_FORMAT 3` ו-`HEX_FORMAT 4`.

**[מקור, שקף 42] מחזור סימולציה** הוא צעד בדיד שחוזר על עצמו: הסימולטור מקדם את הזמן, מעריך אירועים, מעדכן אותות וממשיך. יש שני סוגי מנועים:
1. **Cycle-Based:** מעריך את המערכת רק בגבולות השעון. מהיר.
2. **Event-Driven:** מעריך רק כשקלט או אות משתנים. מדויק, אבל איטי יותר.

**[השלמה]** ה-tb בקורס הוא cycle-based: כל איטרציה של הלולאה היא מחזור אחד, ובה כל המודולים נקראים פעם אחת לפי הסדר.

### תרגילי קוד 9: חלקים של Testbench
**9.1.** כתבי את המערכים tb_signame ו-tb_sig לארבעה אותות.

```text
x_i     TOP_WIDTH       HEX
y_i     TOP_WIDTH       HEX
sel_i   TOP_SEL_WIDTH   DEC
res_o   TOP_WIDTH       BIN
```

**9.2.** אותו דבר עם אות חמישי.

```text
x_i     TOP_WIDTH       HEX
y_i     TOP_WIDTH       HEX
sel_i   TOP_SEL_WIDTH   DEC
res_o   TOP_WIDTH       BIN
cout_o  BIT             BIN
```

**9.3.** כתבי לולאה שעוברת על כל ערכי sel_i וקוראת ל-top בכל איטרציה.

```text
x_i = 0x0F (fixed)    y_i = 0x33 (fixed)    sel_i = 0..3
```

**9.4.** כתבי לולאה שבה x_i עולה ו-y_i יורד באותו זמן.

```text
x_i = 0..15    y_i = 15..0
```

**9.5.** כתבי שתי לולאות מקוננות שעוברות על כל הצירופים.

```text
x_i = 0..15    y_i = 0..15    (256 lines)
```

**9.6.** כתבי את בלוק ההעתקה ל-tb_sig ואת הקריאה שכותבת שורה לקובץ, לארבעת האותות של 9.1.

---

## 10. מידול סדרתי: Latch ו-DFF

### 10.1 העיקרון: `static` הוא זיכרון
**[מקור, שקפים 28–29, 46–49]** רכיב זיכרון ממודל ב-C בעזרת משתנה **`static`**. משתנה כזה שומר את ערכו בין קריאה לקריאה לפונקציה, בדיוק כמו flip-flop ששומר את ערכו בין מחזורי שעון.

**[מקור, שקף 49]** שלושה שימושים ב-`static`:
1. מידול רכיב זיכרון.
2. אות פנימי (חיבור) שמגיע מיציאות `q` או `l`.
3. חוט פנימי שצריך להחזיק ערך בין מחזורי סימולציה.

### 10.2 D-Latch
**[מקור, שקף 28] גרסה 1:**

```c
void dlatch(const logic1* d_i, const logic1* en_i, logic1* y_o)
{
  static logic1 y_l;

  if (en_i->sig)
    y_l.sig = d_i->sig;

  y_o->sig = y_l.sig;
}
```

**[מקור, שקף 29] גרסה 2, עם `clr` ו-`pre`:**

```c
  static logic1 y_l;

  if (clr_i->sig)       y_l.sig = 0;
  else if (pre_i->sig)  y_l.sig = 1;
  else if (en_i->sig)   y_l.sig = d_i->sig;

  y_o->sig = y_l.sig;
```

**[השלמה]** סדר ה-`if` קובע עדיפות: clear לפני preset, ושניהם לפני enable.

### 10.3 DFF
**[מקור, שקפים 46–48]**

```c
// גרסה 1: rst ו-clk
  static logic1 y_q;
  if (rst_i->sig)       y_q.sig = 0;
  else if (clk_i->sig)  y_q.sig = d_i->sig;
  y_o->sig = y_q.sig;

// גרסה 2: מוסיפים pre
  if (rst_i->sig)       y_q.sig = 0;
  else if (pre_i->sig)  y_q.sig = 1;
  else if (clk_i->sig)  y_q.sig = d_i->sig;

// גרסה 3: מוסיפים en
  if (rst_i->sig)       y_q.sig = 0;
  else if (pre_i->sig)  y_q.sig = 1;
  else if (clk_i->sig) {
    if (en_i->sig) y_q.sig = d_i->sig;
  }
```

**[השלמה]** ההבדל בשמות: ב-latch המשתנה נקרא `y_l`, וב-DFF הוא נקרא `y_q` (מוסכמות השמות מפרק 6). בקוד, `clk_i->sig` הוא בדיקה של רמה ולא של עלייה. השקפים 44–45 מסבירים שהדגימה קורית "while the clk=1", ושה-tb אחראי לייצר מחזורי שעון.

### 10.4 שתי תצורות של מידול סדרתי
**[מקור, שקפים 44–45]** הפלט של כל מסלול צירופי בין שני רגיסטרים חייב להתייצב לפני כל שינוי שעון.

- **תצורה 1 (צנרת FF1 → CL1 → FF2 → CL2 → FF3):** בכל שלב:
  1. $b_{sig} = CL1(a_{prev})$
  2. $Sync(a): a_{prev} = a_{sig}$

  בכניסה, $a_{sig} = Input$. ביציאה, $Output = CL2(b_{prev})$ ואחר כך $Sync(b)$.
- **תצורה 2 (מכונת מצבים, רגיסטר ולוגיקה צירופית במשוב):**
  1. $a_{sig} = CL(a_{prev})$
  2. $Sync(a): a_{prev} = a_{sig}$

**[השלמה]** כאן נכנס השדה `prev` של logicX ופונקציית `logicX_sync`. הלוגיקה הצירופית קוראת תמיד מ-`prev` (הערך מלפני השעון), וכותבת ל-`sig`. רק אחרי שכל הלוגיקה חושבה מבצעים `sync`. ככה כל הרגיסטרים "מתעדכנים בבת אחת", כמו בחומרה, גם אם ב-C הקוד רץ שורה אחרי שורה.

### 10.5 כמה מופעים של אותו מודול
**[מקור, שקף 52]** מודול הוא פונקציה, ולכן "מופע" שלו שונה ממופע של אובייקט: אין הקצאה חדשה, אותו קוד נקרא שוב.
- **מודול צירופי טהור:** פשוט קוראים לפונקציה כמה פעמים.
- **מודול עם זיכרון (DFF או latch):** צריך להוסיף ארגומנט עזר (`uint8_t`) עם **מספר המופע**, ולהפוך את משתני ה-`static` ל**מערכים** שהאינדקס שלהם הוא מספר המופע.

**[השלמה] דוגמה:**

```c
void dff(const logic1* rst_i, const logic1* clk_i, const logic1* d_i,
         logic1* y_o, uint8_t inst)
{
  static logic1 y_q[4];          // עד 4 מופעים

  if (rst_i->sig)       y_q[inst].sig = 0;
  else if (clk_i->sig)  y_q[inst].sig = d_i->sig;

  y_o->sig = y_q[inst].sig;
}
```

בלי המערך, שני DFF שונים היו חולקים את אותו `static`, כלומר אותו זיכרון. זה באג.

**[מקור, שקף 50]** דוגמה 1 בשקף היא מעגל עם `DFF2` על `a`/`b` ועל `c`/`d`, שלושה בלוקים צירופיים (`comb1`, `comb2`, `comb3`) ושלושה `DFF1` שמוציאים את `x_o`, `y_o` ו-`z_o`. ה-DFF מופיע שם כמה פעמים, ולכן צריך בדיוק את מנגנון המופעים הזה.

### תרגילי קוד 10: Latch, DFF ומונים
בכל תרגיל כותבים פונקציה שלמה.

**10.1.** כתבי D-latch.

```text
inputs: d_i, en_i    output: y_o    width: 1
```

**10.2.** אותו latch ברוחב אחר.

```text
inputs: d_i, en_i    output: y_o    width: 8
```

**10.3.** כתבי DFF.

```text
inputs: rst_i, clk_i, d_i    output: y_o    width: 1
```

**10.4.** אותו DFF ברוחב אחר.

```text
inputs: rst_i, clk_i, d_i    output: y_o    width: 8
```

**10.5.** אותו DFF עם enable.

```text
inputs: rst_i, clk_i, en_i, d_i    output: y_o    width: 8
```

**10.6.** אותו DFF עם preset.

```text
inputs: rst_i, pre_i, clk_i, d_i    output: y_o    width: 1
```

**10.7.** כתבי רגיסטר שתומך בשני מופעים.

```text
name: reg8    inputs: rst_i, clk_i, d_i (8 bit), inst (uint8_t)    output: y_o (8 bit)
```

**10.8.** כתבי מונה שעולה ב-1.

```text
name: counter4    inputs: rst_i, clk_i    output: cnt_o (4 bit)    signals: cnt_q, cnt_r
```

**10.9.** אותו מונה, שיורד ב-1.

**10.10.** אותו מונה שעולה, עם כניסה נוספת en_i.

**10.11.** אותו מונה שעולה, ברוחב 8 ביט.

---

## 11. מכונות מצבים (FSM)

**[מקור, שקפים 56–64]**
FSM סינכרונית מורכבת מלוגיקה צירופית ומלוגיקה סינכרונית (רגיסטר מצב) עם `clock` ו-`reset`. המצב הנוכחי הוא `pr_state`, והמצב הבא הוא `nx_state`.

| סוג | פלט | מצב הבא |
|---|---|---|
| **Mealy** | $output = f(input, PS)$ | $NS = g(input, PS)$ |
| **Moore** | $output = f(PS)$ | $NS = g(input, PS)$ |
| **Moore, Direct** | $output = PS$ | $NS = g(input, PS)$ |
| **Moore, Autonomous** | $output = f(PS)$ | $NS = g(PS)$, בלי קלט |

**[מקור, שקף 63] דוגמת Mealy:** שני מצבים, `stateA` ו-`stateB`, ו-`rst_i` מוביל ל-`stateA`.
- ב-`stateA`: אם `c_i=0`, נשארים ו-`x_o=a_i`. אם `c_i=1`, עוברים ל-`stateB` ו-`x_o=b_i`.
- ב-`stateB`: אם `c_i=0`, נשארים ו-`x_o=b_i`. אם `c_i=1`, עוברים ל-`stateA` ו-`x_o=a_i`.

**[מקור, שקף 64] דוגמת Moore:** מונה מעגלי ZERO(0000) → ONE(0001) → TWO(0010) → THREE(0011) → FOUR(0100) → FIVE(0101) → ZERO. `rst_i` מוביל ל-ZERO. הפלט הוא המצב עצמו ($output = PS$), ולכן זו Moore direct עם NS=g(PS), כלומר אוטונומית.

**[השלמה] שלד כתיבה של FSM ב-HLM:**

```c
void fsm(const logic1* rst_i, const logic1* clk_i, const logic1* c_i, /* ... */ logic8* x_o)
{
  static logic1 state_q;      // רגיסטר מצב
  logic1 state_r;             // המצב הבא (צירופי)

  // 1. לוגיקה צירופית: מצב הבא ופלט
  switch (state_q.sig) {
    case STATE_A: state_r.sig = c_i->sig ? STATE_B : STATE_A; /* פלט */ break;
    case STATE_B: state_r.sig = c_i->sig ? STATE_A : STATE_B; /* פלט */ break;
    default:      state_r.sig = STATE_A;
  }

  // 2. רגיסטר
  if (rst_i->sig)       state_q.sig = STATE_A;
  else if (clk_i->sig)  state_q.sig = state_r.sig;
}
```

### תרגילי קוד 11: מכונות מצבים
**11.1.** השלימי את שורות הפלט בשלד שלמעלה, לפי דוגמת ה-Mealy.

```text
stateA:  c_i=0 -> x_o = a_i     c_i=1 -> x_o = b_i
stateB:  c_i=0 -> x_o = b_i     c_i=1 -> x_o = a_i
```

**11.2.** כתבי מונה מעגלי כ-FSM מסוג Moore, שבו הפלט הוא המצב.

```text
name: cnt6    states: 0,1,2,3,4,5,0,...    output: state_o (4 bit)
```

**11.3.** אותו מונה עם טווח אחר.

```text
states: 0..9
```

**11.4.** אותו מונה עם טווח אחר.

```text
states: 0..3
```

**11.5.** המונה של 11.2, שמתקדם רק כשהכניסה פעילה.

```text
extra input: en_i
```

---

## 12. זיכרון: RAM ו-ROM

**[מקור, שקפים 65–67]**
- ליבת זיכרון ממומשת כ**מערך חד-ממדי**.
- RAM הוא מערך שקוראים ממנו וכותבים אליו. ROM הוא מערך קבוע (`const`).

```c
#define RAM_ADDR_TYPE  logic10   // 1024 כתובות
#define RAM_DATA_TYPE  logic16
#define RAM_WORD_TYPE  uint16_t

uint16_t DTCM1[1024];            // הזיכרון עצמו: עומק 1024, מילה של 16 ביט

void ram16_sp(
  const logic1*         clk_i,
  const logic1*         wre_i,
  const RAM_ADDR_TYPE*  addr_i,
  const RAM_DATA_TYPE*  data_wr_i,
  // Attributes
  const uint16_t        depth,
  RAM_WORD_TYPE*        MEM,
  // Output
  RAM_DATA_TYPE*        data_rd_o
)
{
  static RAM_ADDR_TYPE addr_q;

  if (clk_i->sig) {
    if (addr_i->sig < depth)
      addr_q.sig = addr_i->sig;
    if (wre_i->sig)
      MEM[addr_q.sig] = data_wr_i->sig;
  }

  data_rd_o->sig = MEM[addr_q.sig];
}
```

ROM (שקף 67) זהה, בלי `wre_i` ובלי `data_wr_i`, והזיכרון מוגדר `const uint16_t DTCM1[1024] = { ... };`.

**[השלמה]** הכתובת עוברת דרך רגיסטר (`addr_q`), ולכן הקריאה **סינכרונית**: הנתון של כתובת חדשה מופיע רק אחרי מחזור שעון. בדיקת `addr_i->sig < depth` מגינה מכתיבה מחוץ למערך.

### תרגילי קוד 12: זיכרון
**12.1.** כתבי שלוש הגדרות של טיפוסים ל-RAM.

```text
depth: 256    word: 8 bit
```

**12.2.** אותו דבר עם גודל אחר.

```text
depth: 64     word: 32 bit
```

**12.3.** כתבי מערך ROM קבוע.

```text
8 words of 8 bit    values: 0, 1, 2, 3, 4, 5, 6, 7
```

**12.4.** אותו דבר עם ערכים אחרים.

```text
8 words of 8 bit    values: 0, 2, 4, 6, 8, 10, 12, 14
```

**12.5.** כתבי מערך RAM ריק.

```text
1024 words of 16 bit
```

---

## 13. הכוונה לפרויקט מעבדה 1 (ALU)

> **שימי לב:** העבודה עוברת בדיקת העתקות, ושני הצדדים נפסלים אם נמצאה העתקה (`LAB1 task.pdf`, עמ' 5). לכן החלק הזה נותן **כיוון, מבנה ונקודות לבדוק**, ולא פתרון מלא. את הקוד כותבים בעצמכם.

### 13.1 מה צריך לבנות
**[מקור, `LAB1 task.pdf` עמ' 3–5]**
ALU גנרי שמקבל שני וקטורים `X` ו-`Y` של n ביט (ברירת המחדל היא n=16) ו-opcode של 5 ביט (`OPC[4:0]`). הוא מוציא `ALURES[n:0]` (n+1 ביט) וארבעה דגלים: `C`, `N`, `Z` ו-`V`. צריך לאמת אותו גם ל-n=8, n=16 ו-n=32.

**שלושה תת-מודולים:** `arithmetic`, `logic` ו-`shifter`. ה-top חייב להיות **מבני**, וקובצי המודל חייבים להיות **בדיוק** `arithmetic.c`, `logic.c`, `shifter.c` ו-`top.c`.

**[מקור, עמ' 4, האיור]** `OPC[4:3]` בוחר את המודול. הכניסות X ו-Y עוברות דרך שערי AND שנפתחים רק למודול שנבחר, ו-MUX בסוף בוחר לפי `OPC[4:3]` את התוצאה והדגלים. `OPC[2:0]` נכנס לכל המודולים ובוחר את הפעולה בתוכם.

**[מקור, `generic.h` בתבנית]**

```c
#define ARITHMETIC_SEL   0b01000
#define SHIFTER_SEL      0b10000
#define LOGIC_SEL        0b11000
#define ALU_MODULE_MASK  0b11000
```

> **[השלמה] שימי לב:** באיור, הסדר של `"10"` ו-`"11"` ליד הבלוקים Logic ו-Shifter נראה הפוך. טבלת ה-ISA ו-`generic.h` קובעות **10 = Shift** ו-**11 = Boolean**. תעבדי לפי `generic.h`.

### 13.2 טבלת הפעולות (ISA)
**[מקור, עמ' 3, טבלה 1]**

| סוג | פעולה | OPC | מה עושה |
|---|---|---|---|
| חשבוני | ADD | 01000 (8) | $Res = X + Y$ |
| | SUB | 01001 (9) | $Res = X - Y$ (משמש גם להשוואות) |
| | MUL | 01010 (10) | $Res = X \cdot Y$ |
| | NEG | 01011 (11) | $Res = -X$ (משלים ל-2) |
| הזזה | SHL | 10000 (16) | הזזה שמאלה ב-$q = Y(k-1 \dots 0)$, $k=\log_2 n$. $Res = X(n-1-q \dots 0)\#(q@0)$, $Carry = X(n-q)$ |
| | SHR | 10011 (19) | הזזה ימינה ב-q. $Res = (q@0)\#X(n-1 \dots q)$, $Carry = X(q-1)$ |
| | RLA | 10110 (22) | $Res = X(n-2 \dots 0)\#0$, $Carry = X(n-1)$ |
| בוליאני | NOTX | 11000 (24) | $\lnot X$ |
| | NOTY | 11001 (25) | $\lnot Y$ |
| | OR | 11010 (26) | $X \lor Y$ |
| | AND | 11011 (27) | $X \land Y$ |
| | XOR | 11100 (28) | $X \oplus Y$ |
| | NOR | 11101 (29) | $\lnot(X \lor Y)$ |
| | NAND | 11110 (30) | $\lnot(X \land Y)$ |
| | XNOR | 11111 (31) | $\lnot(X \oplus Y)$ |

סימון: `#` הוא שרשור, ו-`q@0` הוא q אפסים.

**[השלמה] נקודות שכדאי לשים לב אליהן:**
- **כמות ההזזה** היא רק k הביטים התחתונים של Y. בשביל זה קיים `SHIFT_MASK` ב-`generic.h` (`0xF` ל-n=16).
- **RLA** נקרא בטבלה "Rotate Left", אבל לפי הנוסחה נכנס **0** מימין, ולא הביט שיצא משמאל. ממשים לפי הנוסחה, וזה גם מה שה-golden model מראה (`x=6 → 12`, `x=0x15 → 0x2A`).
- **מקרה קצה q=0** ב-SHL וב-SHR: הנוסחאות $X(n-q)$ ו-$X(q-1)$ מצביעות על ביט שלא קיים. צריך להחליט ולבדוק מול ה-golden model. הקלטים של ה-tb הנתון אולי לא מכסים את זה, אז כדאי לבדוק בעצמך.

### 13.3 הפורטים (מהתבנית)
**[מקור, `source/*.c`]**
- כל תת-מודול: `x_i`, `y_i` (`TOP_TYPE_I`), `opc_i` (`TOP_OPC_TYPE`), ופלט `res_o` (`TOP_TYPE_O`, n+1 ביט), כאשר **`carry = res_o[n]`**.
- ב-`logic`, ההערה בתבנית אומרת במפורש: `carry=res_o[n]=0`.
- `top`: אותם קלטים, ובנוסף `alures_o`, `Cflag_o`, `Nflag_o`, `Zflag_o` ו-`Vflag_o` (כל דגל הוא `logic1`).

### 13.4 הדגלים
**[מקור, עמ' 5, טבלה 2]**
- **V (Overflow):** רק ב-ADD וב-SUB, כשהתוצאה חורגת מהטווח של מספר עם סימן.
  - ADD: חיובי + חיובי = שלילי, או שלילי + שלילי = חיובי.
  - SUB: חיובי − שלילי = שלילי, או שלילי − חיובי = חיובי.
  - **חובה** לכתוב קודם ידנית משוואה בוליאנית מצומצמת ל-V, לפני המימוש.
- **Z:** 1 כשהתוצאה 0.
- **C:** 1 כשיש carry.
- **N:** 1 כשהתוצאה שלילית.

**[השלמה, מתוך `golden_model1/output/list.txt`] מה רואים ב-golden model ל-n=16:**
- `C` שווה לביט `alures_o[16]`. למשל ב-SUB של `1 − 30` התוצאה היא `1 1111111111100011` ו-C=1. ב-NEG של 3 התוצאה היא `1 1111111111111101` ו-C=1.
- `N` שווה לביט `alures_o[15]`, כלומר ה-MSB של n הביטים. למשל NOTX של 7 נותן N=1.
- בפעולות בוליאניות C=0.
- V=0 בכל השורות של ה-tb הנתון. ה-tb **לא** בודק overflow, ולכן חייבים להוסיף בדיקות משלך.
- לא ברור מהנתונים אם Z נבדק על n ביטים או על n+1. כדאי לבנות מקרה בדיקה שמכריע (למשל SHL שבו כל n הביטים מתאפסים אבל יש carry), ולהשוות.

### 13.5 מלכודות C שכדאי להכיר מראש
**[השלמה]**
1. **חיתוך של bit-field:** `res_o->sig` הוא n+1 ביט. אם מחשבים `x + y` לתוך משתנה של n ביט, ה-carry נעלם. חשבי לתוך משתנה ביניים רחב (`_v`) ורק אחר כך הציבי.
2. **n=32:** הטיפוס `logic33` בנוי על `uint64_t`. אם `x_i->sig + y_i->sig` מחושב ב-`uint32_t`, ה-carry נעלם **לפני** ההשמה. צריך להמיר ל-`uint64_t` לפני החישוב. (ב-golden model 2, `0x100 + 0xFFFFFF1F` נותן `0x10000001F` עם C=1.)
3. **SUB ו-NEG:** ה-golden model מראה שהתוצאה היא חישוב "מודולו $2^{n+1}$". למשל `1 − 30` נותן ביט 16 דלוק. חישוב ב-unsigned וחיתוך ל-n+1 ביט נותן את זה.
4. **`~` על bit-field** הופך גם את הביטים העליונים של ה-int, ואז החיתוך בהשמה מנקה אותם. לכן `NOTX` ב-n ביט הוא `(~x) & TOP_MASK_I`, וביט n צריך להיות 0. (ב-golden: NOTX של 7 נותן `0 1111111111111000`.)
5. **הזזה ב-C בכמות ≥ רוחב הטיפוס** היא undefined behavior. עם `SHIFT_MASK` זה לא יקרה, כל עוד לא שוכחים להפעיל אותו.

### 13.6 קומפילציה והרצה
**[מקור, שקפים 33–34]** פרויקט ה-CLion יושב ב-`C:\TestPrograms\CLion`, ומריצים את `tb.c` דרך Run Configuration מסוג **C/C++ File** (Edit Configurations ואז Source file = `...\HLM\tb.c`).

**[מקור, `tb.c`]** נתיב קובץ הפלט קבוע בקוד: `C:\\TestPrograms\\CLion\\output\\list.txt`. אם הפרויקט לא יושב שם, ה-tb ייכשל בפתיחת הקובץ.

**[השלמה, בדקתי על התבנית]** `top.c` עושה `#include` לקובצי ה-`.c` של תת-המודולים, ו-`tb.c` עושה `#include` ל-`top.c`. לכן:
- `gcc tb.c` מתקמפל בהצלחה (בדקתי עם ה-MinGW של CLion).
- הרצה דרך ה-CMake target, שמקמפל את כל ה-`.c` בנפרד, נכשלת בשגיאת `multiple definition` (גם את זה בדקתי). לכן משתמשים בקונפיגורציית C/C++ File, כמו בשקף.

### 13.7 סדר עבודה מומלץ
**[מקור, עמ' 6]** "בנו test bench לכל מודול בנפרד, אחרת תבזבזו הרבה זמן על דיבוג של המערכת כולה." **[השלמה]** סדר מומלץ:

1. **לפני הקוד:** לגזור על הנייר את המשוואה של V (תרגיל 13.3), ולכתוב לכל פעולה איך מחושבים C ו-N.
2. **`logic.c`:** הכי פשוט. `switch` על `opc_i`, ואופרטור אחד בכל `case`. carry=0. לבדוק עם tb קטן.
3. **`arithmetic.c`:** ADD ו-SUB עם משתנה ביניים רחב, אחר כך MUL ו-NEG. לבדוק במיוחד מקרי overflow.
4. **`shifter.c`:** לחלץ את q עם `SHIFT_MASK`, ולממש SHL, SHR ו-RLA. לבדוק את ה-carry ואת q=0.
5. **`top.c` מבני:** חוטים `_w` לכניסות המסוננות ולתוצאה של כל מודול. לקרוא לשלושת המודולים, לבחור לפי `opc & ALU_MODULE_MASK`, ולחשב דגלים.
6. **הרצה עם ה-tb הנתון והשוואה** של `list.txt` מול `golden_model1/output/list.txt` בעזרת TextDiff.
7. **החלפה ל-n=32** (להעתיק את `generic.h` של `golden_model2`, להריץ את ה-`tb.c` שלו) ולהשוות מול `golden_model2/output/list.txt`.
8. **n=8:** אין golden model. צריך לכתוב בעצמך `generic.h` עם `logic8`/`logic9`, מסכות ו-`SHIFT_MASK=0x7`, ולבדוק כמה מקרים ידנית.
9. **בדיקות משלך** ל-V, ל-q=0 ול-Z. ה-tb הנתון לא מכסה אותם.

> **[מקור] חשוב:** ב-`generic.h` מותר רק **להוסיף** הגדרות, ואסור למחוק. הפרויקט חייב להתקמפל עם קובצי ה-tb הנתונים.
>
> **[השלמה]** ה-`generic.h` של ה-golden models מכיל פעולות נוספות (`INC`, `DEC`, `SHLA`, `MERGELN` ועוד) ואת `CONSOLE_PRINT_EN`. ה-`tb.c` של התבנית משתמש ב-`CONSOLE_PRINT_EN`, שלא מוגדר ב-`generic.h` של התבנית (בתנאי `#if` הוא פשוט נחשב 0). מותר להוסיף את ההגדרה.

### 13.8 צ'קליסט הגשה
**[מקור, עמ' 7]**
- [ ] עבודה בזוגות.
- [ ] הקוד מתועד היטב.
- [ ] קובץ `id1_id2.zip` (`id1 < id2`), ומעלה אותו רק מי שה-id שלו id1.
- [ ] ב-ZIP יש **רק** את התיקיות:
  - `HLM`: הקוד, עם תת-התיקיות `header`, `lib` ו-`source`.
  - `TB`: לכל אחד מ-test model 1 ו-2, תיקייה עם ה-`tb.c` וה-`generic.h` שבהם השתמשת, ותיקיית `output` עם `list.txt`.
  - `DOC`: הקובץ `pre.pdf` עם רשימת קובצי ה-`.c` ותיאור פונקציונלי קצר לכל אחד.
- [ ] הקוד מתקמפל בלי שגיאות.
- **ציון:** 10% תיעוד, 90% ניתוח ובדיקה.

### תרגילי קוד 13: תבניות קטנות למעבדה
התבניות האלה חוזרות במעבדה. הן כתובות על מודול לדוגמה של 4 ביט, ולא על ה-ALU עצמו. בכל התרגילים:

```c
const logic4* x_i;
const logic4* y_i;
logic5*       res_o;
```

**13.1.** חשבי סכום לתוך משתנה ביניים, והציבי אותו ביציאה.

```text
sum_v = x + y    (uint8_t)    ->  res_o
```

**13.2.** אותו דבר עם חיסור.

```text
dif_v = x - y    (uint8_t)    ->  res_o
```

**13.3.** קראי את ביט ה-carry מהתוצאה.

```text
c_o (logic1) = res_o bit 4
```

**13.4.** קראי את ביט הסימן מהתוצאה.

```text
n_o (logic1) = res_o bit 3
```

**13.5.** חשבי דגל אפס.

```text
z_o (logic1) = 1 if res_o[3:0] == 0
```

**13.6.** חלצי את כמות ההזזה מהביטים התחתונים של y.

```text
q = y_i bits 1..0
```

**13.7.** כתבי switch על opc_i (logic2) עם ארבעה מקרים.

```text
0 = x AND y    1 = x OR y    2 = x XOR y    3 = NOT x
```

**13.8.** אותו switch עם פעולות אחרות.

```text
0 = x NAND y   1 = x NOR y   2 = x XNOR y   3 = NOT y
```

**13.9.** חשבי סכום של שני אותות של 32 ביט בלי לאבד את ה-carry.

```text
x_i, y_i: logic32    sum_v: uint64_t
```

---

## 14. פתרונות

<details>
<summary>תרגילי קוד 2</summary>

```c
void and2  (const logic1* a_i, const logic1* b_i, logic1* y_o)    // 2.1
void or2   (const logic1* a_i, const logic1* b_i, logic1* y_o)    // 2.2
void xor2  (const logic1* a_i, const logic1* b_i, logic1* y_o)    // 2.3
void not1  (const logic1* a_i, logic1* y_o)                       // 2.4
void adder8(const logic8* a_i, const logic8* b_i, logic9* sum_o)  // 2.5
void sub16 (const logic16* a_i, const logic16* b_i, logic17* dif_o)  // 2.6

void mux2(const logic8* a_i, const logic8* b_i,                   // 2.7
          const logic1* s_i, logic8* y_o)

void mux4(const logic8* a_i, const logic8* b_i,                   // 2.8
          const logic8* c_i, const logic8* d_i,
          const logic1* s0_i, const logic1* s1_i, logic8* y_o)
```
</details>

<details>
<summary>תרגילי קוד 4</summary>

```c
logic1  a; a.sig = 1;              // 4.1
logic4  b; b.sig = 0b1010;         // 4.2
logic5  c; c.sig = 0b10110;        // 4.3
logic8  d; d.sig = 0x3C;           // 4.4
logic16 e; e.sig = 0xBEEF;         // 4.5
logic32 f; f.sig = 0x12345678;     // 4.6

// 4.7
#define MY_TYPE   logic8
#define MY_WIDTH  8
#define MY_MASK   0xFF
// 4.8
#define MY_TYPE   logic16
#define MY_WIDTH  16
#define MY_MASK   0xFFFF
// 4.9
#define MY_TYPE   logic32
#define MY_WIDTH  32
#define MY_MASK   0xFFFFFFFF
```
</details>

<details>
<summary>תרגילי קוד 5</summary>

```c
v.sig |= BIT0;                              // 5.1
v.sig |= BIT2;                              // 5.2
v.sig |= BIT6;                              // 5.3
v.sig &= ~BIT1;                             // 5.4
v.sig &= ~BIT4;                             // 5.5
v.sig &= ~BIT7;                             // 5.6
v.sig ^= BIT0;                              // 5.7
v.sig ^= BIT5;                              // 5.8
v.sig ^= 0xF0;                              // 5.9
b.sig = (v.sig >> 7) & 1;                   // 5.10
b.sig = (v.sig >> 3) & 1;                   // 5.11
h.sig = (v.sig >> 4) & 0xF;                 // 5.12
l.sig = v.sig & 0xF;                        // 5.13
v.sig = (v.sig & ~0x0F) | 0b0101;           // 5.14
v.sig = (v.sig & ~0xF0) | (0b0101 << 4);    // 5.15
v.sig = (v.sig & ~0xC0) | (0b01 << 6);      // 5.16

p.sig = (p.sig & 0xFFFF00FF) | (q.sig << 8);    // 5.17
p.sig = (p.sig & 0xFF00FFFF) | (q.sig << 16);   // 5.18
q.sig = (p.sig >> 8) & 0xFF;                    // 5.19
q.sig = (p.sig >> 24) & 0xFF;                   // 5.20
```
</details>

<details>
<summary>תרגילי קוד 8</summary>

```c
// 8.1 dataflow
void mux2(const logic8* a_i, const logic8* b_i, const logic1* s_i, logic8* y_o)
{
  logic8 s_w;
  s_w.sig = s_i->sig ? 0xFF : 0x00;
  y_o->sig = (a_i->sig & ~s_w.sig) | (b_i->sig & s_w.sig);
}

// 8.2 if/else
{
  logic8 y_w;
  if (!s_i->sig) y_w.sig = a_i->sig;
  else           y_w.sig = b_i->sig;
  y_o->sig = y_w.sig;
}

// 8.3 switch
{
  logic8 y_w;
  switch (s_i->sig) {
    case 0:  y_w.sig = a_i->sig; break;
    case 1:  y_w.sig = b_i->sig; break;
    default: y_w.sig = 0;
  }
  y_o->sig = y_w.sig;
}

// 8.4
y_o->sig = s_i->sig ? b_i->sig : a_i->sig;

// 8.5
void dec2to4(const logic2* a_i, logic4* y_o)
{
  logic4 y_w;
  switch (a_i->sig) {
    case 0b00: y_w.sig = 0b0001; break;
    case 0b01: y_w.sig = 0b0010; break;
    case 0b10: y_w.sig = 0b0100; break;
    case 0b11: y_w.sig = 0b1000; break;
    default:   y_w.sig = 0;
  }
  y_o->sig = y_w.sig;
}

// 8.6
y_o->sig = 1 << a_i->sig;

// 8.7 - 8.12
void and8 (const logic8* a_i, const logic8* b_i, logic8* y_o) { y_o->sig =   a_i->sig & b_i->sig;  }
void or8  (const logic8* a_i, const logic8* b_i, logic8* y_o) { y_o->sig =   a_i->sig | b_i->sig;  }
void xor8 (const logic8* a_i, const logic8* b_i, logic8* y_o) { y_o->sig =   a_i->sig ^ b_i->sig;  }
void nand8(const logic8* a_i, const logic8* b_i, logic8* y_o) { y_o->sig = ~(a_i->sig & b_i->sig); }
void nor8 (const logic8* a_i, const logic8* b_i, logic8* y_o) { y_o->sig = ~(a_i->sig | b_i->sig); }
void not8 (const logic8* a_i, logic8* y_o)                    { y_o->sig = ~a_i->sig; }

// 8.13
void adder8(const logic8* a_i, const logic8* b_i, logic9* sum_o)
{
  uint16_t sum_v = (uint16_t)a_i->sig + (uint16_t)b_i->sig;
  sum_o->sig = sum_v;
}

// 8.14
void sub8(const logic8* a_i, const logic8* b_i, logic9* dif_o)
{
  uint16_t dif_v = (uint16_t)a_i->sig - (uint16_t)b_i->sig;
  dif_o->sig = dif_v;          // נחתך ל-9 ביט
}

// 8.15
void alu_mini(const logic8* x_i, const logic8* y_i, const logic2* sel_i, logic8* res_o)
{
  logic8 and_w, or_w, xor_w;
  logic9 add_w;

  and8(x_i, y_i, &and_w);
  or8 (x_i, y_i, &or_w);
  xor8(x_i, y_i, &xor_w);
  adder8(x_i, y_i, &add_w);

  switch (sel_i->sig) {
    case 0:  res_o->sig = and_w.sig; break;
    case 1:  res_o->sig = or_w.sig;  break;
    case 2:  res_o->sig = xor_w.sig; break;
    case 3:  res_o->sig = add_w.sig; break;
    default: res_o->sig = 0;
  }
}
```
</details>

<details>
<summary>תרגילי קוד 9</summary>

```c
// 9.1
char* tb_signame[TB_SIG_NUM] = { "x_i", "y_i", "sel_i", "res_o" };
int64_t tb_sig[TB_SIG_NUM][6] = {
  {0, TOP_WIDTH,     HEX_FORMAT},
  {0, TOP_WIDTH,     HEX_FORMAT},
  {0, TOP_SEL_WIDTH, DEC_FORMAT},
  {0, TOP_WIDTH,     BIN_FORMAT}
};

// 9.2 (וגם TB_SIG_NUM = 5 ב-generic.h)
char* tb_signame[TB_SIG_NUM] = { "x_i", "y_i", "sel_i", "res_o", "cout_o" };
int64_t tb_sig[TB_SIG_NUM][6] = {
  {0, TOP_WIDTH,     HEX_FORMAT},
  {0, TOP_WIDTH,     HEX_FORMAT},
  {0, TOP_SEL_WIDTH, DEC_FORMAT},
  {0, TOP_WIDTH,     BIN_FORMAT},
  {0, BIT,           BIN_FORMAT}
};

// 9.3
x_i.sig = 0x0F;
y_i.sig = 0x33;
for (int s = 0; s < 4; s++) {
  sel_i.sig = s;
  top(&x_i, &y_i, &sel_i, &res_o);
}

// 9.4
for (int line = 0; line < 16; line++) {
  x_i.sig = line;
  y_i.sig = 15 - line;
  top(&x_i, &y_i, &sel_i, &res_o);
}

// 9.5
for (int a = 0; a < 16; a++) {
  for (int b = 0; b < 16; b++) {
    x_i.sig = a;
    y_i.sig = b;
    top(&x_i, &y_i, &sel_i, &res_o);
  }
}

// 9.6
{
  int k = 0;
  tb_sig[k++][0] = x_i.sig;
  tb_sig[k++][0] = y_i.sig;
  tb_sig[k++][0] = sel_i.sig;
  tb_sig[k++][0] = res_o.sig;
}
sim_circuit_io_list(tb_sig, TB_SIG_NUM, flist_ptr);
```
</details>

<details>
<summary>תרגילי קוד 10</summary>

```c
// 10.1
void dlatch(const logic1* d_i, const logic1* en_i, logic1* y_o)
{
  static logic1 y_l;
  if (en_i->sig) y_l.sig = d_i->sig;
  y_o->sig = y_l.sig;
}

// 10.2: אותו דבר, עם logic8 במקום logic1 ב-d_i, ב-y_o וב-y_l.

// 10.3
void dff(const logic1* rst_i, const logic1* clk_i, const logic1* d_i, logic1* y_o)
{
  static logic1 y_q;
  if (rst_i->sig)       y_q.sig = 0;
  else if (clk_i->sig)  y_q.sig = d_i->sig;
  y_o->sig = y_q.sig;
}

// 10.4: אותו דבר עם logic8.

// 10.5 (גוף הפונקציה)
  static logic8 y_q;
  if (rst_i->sig)       y_q.sig = 0;
  else if (clk_i->sig) {
    if (en_i->sig) y_q.sig = d_i->sig;
  }
  y_o->sig = y_q.sig;

// 10.6 (גוף הפונקציה)
  static logic1 y_q;
  if (rst_i->sig)       y_q.sig = 0;
  else if (pre_i->sig)  y_q.sig = 1;
  else if (clk_i->sig)  y_q.sig = d_i->sig;
  y_o->sig = y_q.sig;

// 10.7
void reg8(const logic1* rst_i, const logic1* clk_i, const logic8* d_i,
          logic8* y_o, uint8_t inst)
{
  static logic8 y_q[2];
  if (rst_i->sig)       y_q[inst].sig = 0;
  else if (clk_i->sig)  y_q[inst].sig = d_i->sig;
  y_o->sig = y_q[inst].sig;
}

// 10.8
void counter4(const logic1* rst_i, const logic1* clk_i, logic4* cnt_o)
{
  static logic4 cnt_q;
  logic4 cnt_r;

  cnt_r.sig = cnt_q.sig + 1;
  if (rst_i->sig)       cnt_q.sig = 0;
  else if (clk_i->sig)  cnt_q.sig = cnt_r.sig;

  cnt_o->sig = cnt_q.sig;
}

// 10.9:  cnt_r.sig = cnt_q.sig - 1;
// 10.10: else if (clk_i->sig) { if (en_i->sig) cnt_q.sig = cnt_r.sig; }
// 10.11: אותו קוד כמו 10.8, עם logic8 במקום logic4.
```
</details>

<details>
<summary>תרגילי קוד 11</summary>

```c
// 11.1
case STATE_A: state_r.sig = c_i->sig ? STATE_B : STATE_A;
              x_o->sig    = c_i->sig ? b_i->sig : a_i->sig;  break;
case STATE_B: state_r.sig = c_i->sig ? STATE_A : STATE_B;
              x_o->sig    = c_i->sig ? a_i->sig : b_i->sig;  break;

// 11.2
void cnt6(const logic1* rst_i, const logic1* clk_i, logic4* state_o)
{
  static logic4 state_q;
  logic4 state_r;

  state_r.sig = (state_q.sig == 5) ? 0 : state_q.sig + 1;

  if (rst_i->sig)       state_q.sig = 0;
  else if (clk_i->sig)  state_q.sig = state_r.sig;

  state_o->sig = state_q.sig;
}

// 11.3: (state_q.sig == 9)
// 11.4: (state_q.sig == 3)
// 11.5: state_r.sig = en_i->sig ? ((state_q.sig == 5) ? 0 : state_q.sig + 1) : state_q.sig;
```
</details>

<details>
<summary>תרגילי קוד 12</summary>

```c
// 12.1
#define RAM_ADDR_TYPE  logic8
#define RAM_DATA_TYPE  logic8
#define RAM_WORD_TYPE  uint8_t

// 12.2
#define RAM_ADDR_TYPE  logic6
#define RAM_DATA_TYPE  logic32
#define RAM_WORD_TYPE  uint32_t

const uint8_t ROM_A[8] = {0, 1, 2, 3, 4, 5, 6, 7};     // 12.3
const uint8_t ROM_B[8] = {0, 2, 4, 6, 8, 10, 12, 14};  // 12.4
uint16_t RAM_A[1024];                                  // 12.5
```
</details>

<details>
<summary>תרגילי קוד 13</summary>

```c
uint8_t sum_v = x_i->sig + y_i->sig;  res_o->sig = sum_v;   // 13.1
uint8_t dif_v = x_i->sig - y_i->sig;  res_o->sig = dif_v;   // 13.2 (נחתך ל-5 ביט)
c_o->sig = (res_o->sig >> 4) & 1;                           // 13.3
n_o->sig = (res_o->sig >> 3) & 1;                           // 13.4
z_o->sig = ((res_o->sig & 0xF) == 0);                       // 13.5
q = y_i->sig & 0x3;                                         // 13.6

// 13.7
switch (opc_i->sig) {
  case 0:  res_o->sig = x_i->sig & y_i->sig; break;
  case 1:  res_o->sig = x_i->sig | y_i->sig; break;
  case 2:  res_o->sig = x_i->sig ^ y_i->sig; break;
  case 3:  res_o->sig = ~x_i->sig;           break;
  default: res_o->sig = 0;
}

// 13.8
switch (opc_i->sig) {
  case 0:  res_o->sig = ~(x_i->sig & y_i->sig); break;
  case 1:  res_o->sig = ~(x_i->sig | y_i->sig); break;
  case 2:  res_o->sig = ~(x_i->sig ^ y_i->sig); break;
  case 3:  res_o->sig = ~y_i->sig;              break;
  default: res_o->sig = 0;
}

// 13.9
uint64_t sum_v = (uint64_t)x_i->sig + (uint64_t)y_i->sig;
```

שימי לב: ב-13.7 וב-13.8, `~` בתוך `logic4` נחתך אוטומטית ל-4 ביט. כשהיציאה רחבה יותר (כמו `res_o` של n+1 ביט במעבדה), צריך מסכה כדי שהביט העליון יישאר 0.
</details>
