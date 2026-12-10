#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Exercise 2 - local pre-tests (the same checks as the VPL pre-tests).
#
# How to run: put this file in the folder of your ex2.c and run
#     python pretests.py          (Windows)
#     python3 pretests.py         (Mac / Linux)
# You may also give the path of your ex2.c:  python pretests.py C:\path\to\ex2.c
#
# The script finds a C compiler (gcc / clang / MinGW of CLion / Visual Studio),
# compiles ex2.c, runs the 4 visible tests and prints the same checks and the
# same pre-tests score as VPL. Nothing to edit.
# The final grade includes more (hidden) tests, which are NOT in this file.

import os, re, sys, shutil, subprocess, glob, time, json

RUN_TIMEOUT_VPL = 2        # seconds per run on VPL
RUN_TIMEOUT = 10           # seconds per run here (a new program can start slowly on a PC)
STACK_LIMIT = 1024 * 1024  # 1 MB stack, as on VPL
CONSOLE_SHARE = 0.3
SPACING_CREDIT = 0.75
CANCELED_SHARE = 1.0 / 3
SEP = "-" * 10
OUT_FILES = ["%d.txt" % i for i in range(10)] + ["canceled.txt"]
WIN = sys.platform.startswith("win")
MAC = sys.platform == "darwin"

# The visible tests: inputs, weights and the expected output (as produced by ex2.exe).
DATA = json.loads(r'''{
 "tests": [
  {
   "name": "Example from the assignment (univ00, univ89)",
   "hint": "The example files given with the assignment.",
   "univs": {
    "0": [
     "Testi                         00000000020",
     "James Bond                    00000000718",
     "James Bond                    00000000728",
     "Cahck Noris                   00000888810",
     "Cahck Noris                   00000888821",
     "Cahck Noris                   00000888827",
     "Shuki Muki                    11111111120",
     "Shuki Muki                    11111111112",
     "Shuki Muki                    11111111113",
     "Donald Tramp                  22222222221",
     "Donald Tramp                  22222222210",
     "Donald Tramp                  22222222222",
     "Donald Tramp                  22222222223",
     "BenEl Tavori                  33333333315",
     "BenEl Tavori                  33333333316",
     "int float                     44444444427",
     "Static                        77777777715"
    ],
    "89": [
     "Testi                         00000000010",
     "Donald dack                   00006888810",
     "Donald dack                   00006888821",
     "Donald dack                   00006888827",
     "BB King                       45454545410",
     "Static                        77777777716",
     "bela theDuck                  88888888819",
     "Mishehu                       99999999910"
    ]
   },
   "console": "Voting universities:\n=====================\nuniv00\nuniv89\n----------\nThere is only one elected head, #0 with 4 votes.\n----------\nThere is only one elected for member1, #7 with 3 votes.\n----------\nThere is only one elected for member2, #1 with 2 votes.\n----------\n",
   "files": {
    "0.txt": "0000088881\n0000688881\n4545454541\n9999999991\n",
    "1.txt": "0000088882\n0000688882\n",
    "2.txt": "",
    "3.txt": "",
    "4.txt": "",
    "5.txt": "",
    "6.txt": "",
    "7.txt": "0000088882\n0000688882\n4444444442\n",
    "8.txt": "",
    "9.txt": "8888888881\n",
    "canceled.txt": "0000000001\n0000000073\n1111111112\n2222222222\n3333333332\n7777777771\n"
   }
  },
  {
   "name": "One university, all votes valid",
   "hint": "Valid votes are written to the candidate files and the summary is printed.",
   "univs": {
    "5": [
     "Dana Levi                     10000000113",
     "Dana Levi                     10000000124",
     "Dana Levi                     10000000125",
     "Avi Cohen                     10000000213",
     "Avi Cohen                     10000000224",
     "Noa Mizrahi                   20000000026"
    ]
   },
   "console": "Voting universities:\n=====================\nuniv05\n----------\nThere is only one elected head, #3 with 2 votes.\n----------\nThere is only one elected for member1, #4 with 2 votes.\n----------\nThere were more than one elected for member2:\n5\n6\nwith 1 votes.\n----------\n",
   "files": {
    "0.txt": "",
    "1.txt": "",
    "2.txt": "",
    "3.txt": "1000000011\n1000000021\n",
    "4.txt": "1000000012\n1000000022\n",
    "5.txt": "1000000012\n",
    "6.txt": "2000000002\n",
    "7.txt": "",
    "8.txt": "",
    "9.txt": "",
    "canceled.txt": ""
   }
  },
  {
   "name": "Only member votes, no head votes",
   "hint": "The message when nobody voted for the head; member1 and member2 winners.",
   "univs": {
    "12": [
     "Maya Biton                    30000000121",
     "Maya Biton                    30000000122",
     "Omer Friedman                 30000000221"
    ]
   },
   "console": "Voting universities:\n=====================\nuniv12\n----------\nThere were no votes for the head.\n----------\nThere is only one elected for member1, #1 with 2 votes.\n----------\nThere is only one elected for member2, #2 with 1 votes.\n----------\n",
   "files": {
    "0.txt": "",
    "1.txt": "3000000012\n3000000022\n",
    "2.txt": "3000000012\n",
    "3.txt": "",
    "4.txt": "",
    "5.txt": "",
    "6.txt": "",
    "7.txt": "",
    "8.txt": "",
    "9.txt": "",
    "canceled.txt": ""
   }
  },
  {
   "name": "Disqualification 1: same student in two universities",
   "hint": "A student who voted in more than one university is written to canceled.txt with code 1.",
   "univs": {
    "3": [
     "Eitan Katz                    12345678914",
     "Tamar Golan                   55555555514"
    ],
    "40": [
     "Eitan Katz                    12345678924",
     "Ido Shapira                   66666666629"
    ]
   },
   "console": "Voting universities:\n=====================\nuniv03\nuniv40\n----------\nThere is only one elected head, #4 with 1 votes.\n----------\nThere is only one elected for member1, #9 with 1 votes.\nThere were no votes for member2.\n----------\n",
   "files": {
    "0.txt": "",
    "1.txt": "",
    "2.txt": "",
    "3.txt": "",
    "4.txt": "5555555551\n",
    "5.txt": "",
    "6.txt": "",
    "7.txt": "",
    "8.txt": "",
    "9.txt": "6666666662\n",
    "canceled.txt": "1234567891\n"
   }
  }
 ],
 "weights": {
  "Required function signatures": 1,
  "Provided functions and structs are kept": 1,
  "Files are used only through readFile and writeFile": 1,
  "Required functions are really used": 1,
  "Console format: title and separators": 1,
  "Console format: election results and separators": 1,
  "Example from the assignment (univ00, univ89)": 4,
  "One university, all votes valid": 3,
  "Only member votes, no head votes": 2,
  "Disqualification 1: same student in two universities": 3
 }
}''')
WEIGHTS = DATA["weights"]

report = []


def say(line=""):
    report.append(line)
    try:
        print(line)
    except UnicodeEncodeError:
        print(line.encode("ascii", "replace").decode("ascii"))


def pre(t):
    return ">" + t


def block(title, lines=()):
    say(title)
    for l in lines:
        say("      " + l[1:] if l.startswith(">") else "    " + l)


# --------------------------------------------------------- console format
HEAD_FORMS = ["There were no votes for the head.",
              "There is only one elected head, #<d> with <n> votes.",
              "There were more than one elected for head:   (then one line per candidate, then 'with <n> votes.')"]
MEMBER_FORMS = ["There were no votes for any member.",
                "There were more than one elected for member1:   (then one line per candidate, then 'with <n> votes.')",
                "There is only one elected for member1, #<d> with <n> votes.   (then the member2 part)"]
MEMBER2_FORMS = ["There were no votes for member2.   (directly after the member1 line)",
                 SEP + "   and then: There is only one elected for member2, #<d> with <n> votes.",
                 SEP + "   and then: There were more than one elected for member2:   (then the candidates and 'with <n> votes.')"]


def console_header_problem(text):
    lines = text.split("\n")
    want = ["Voting universities:", "====================="]
    for i, w in enumerate(want):
        got = lines[i] if i < len(lines) else None
        if got != w:
            return ["Line %d should be exactly:" % (i + 1), pre("  " + repr(w)),
                    "Your line:", pre("  " + (repr(got) if got is not None else "(missing)"))]
    if SEP not in lines[2:]:
        return ["After the title line a separator line %r is expected (the list of universities is not checked)." % SEP]
    return None


def console_summary_problem(text):
    lines = text.split("\n")
    if not text.endswith("\n"):
        return ["The console output must end with a newline after the last %r line." % SEP]
    lines = lines[:-1]
    try:
        i = lines.index(SEP)
    except ValueError:
        return ["No separator line %r was found." % SEP]
    st = {"i": i}

    def bad(what, forms):
        j = st["i"]
        got = repr(lines[j]) if j < len(lines) else "(nothing - your output ends here)"
        r = ["Line %d does not fit the format of %s." % (j + 1, what), "Your line:", pre("  " + got),
             "Allowed forms:"]
        return r + [pre("  " + f) for f in forms]

    def take(rx):
        j = st["i"]
        if j < len(lines) and re.match(rx + r"$", lines[j]):
            st["i"] += 1
            return True
        return False

    def tie():
        k = 0
        while take(r"\d"):
            k += 1
        return k >= 2 and take(r"with [1-9]\d* votes?\.")

    tie_forms = ["one line per candidate number (e.g. '3'), at least two of them", "with <n> votes."]
    if not take(re.escape(SEP)):
        return bad("the separator", [SEP])
    if take(r"There were no votes for the head\.") or take(r"There is only one elected head, #\d with [1-9]\d* votes?\."):
        pass
    elif take(r"There were more than one elected for head:"):
        if not tie():
            return bad("a tie list", tie_forms)
    else:
        return bad("the head result", HEAD_FORMS)
    if not take(re.escape(SEP)):
        return bad("the separator", [SEP])
    if take(r"There were no votes for any member\."):
        pass
    elif take(r"There were more than one elected for member1:"):
        if not tie():
            return bad("a tie list", tie_forms)
    elif take(r"There is only one elected for member1, #\d with [1-9]\d* votes?\."):
        if take(r"There were no votes for member2\."):
            pass
        elif take(re.escape(SEP)):
            if take(r"There is only one elected for member2, #\d with [1-9]\d* votes?\."):
                pass
            elif take(r"There were more than one elected for member2:"):
                if not tie():
                    return bad("a tie list", tie_forms)
            else:
                return bad("the member2 result", MEMBER2_FORMS[1:])
        else:
            return bad("the member2 result", MEMBER2_FORMS)
    else:
        return bad("the member result", MEMBER_FORMS)
    if not take(re.escape(SEP)):
        return bad("the last separator", [SEP])
    if st["i"] != len(lines):
        return bad("the end of the output (nothing should be printed after the last separator)", ["(nothing)"])
    return None


# ------------------------------------------------------------ static checks
TYPEWORDS = {"int", "char", "void", "university", "studentVote", "output", "unsigned",
             "long", "short", "signed", "float", "double"}
STORAGE = {"static", "extern", "inline"}

REQUIRED = [
    ("loadUniversities", "void", ["university*"], "void loadUniversities(university univs[])"),
    ("parseRecord", "void", ["const char*", "studentVote*"], "void parseRecord(const char *line, studentVote *s)"),
    ("processVotes", "void", ["university*", "output*", "output*", "int*[10]"],
     "void processVotes(university univs[], output candidates[], output *canceled, int votes[2][NUM_CANDIDATES])"),
    ("writeOutputs", "void", ["output*", "output*"], "void writeOutputs(output candidates[], output *canceled)"),
    ("printSummary", "void", ["int*[10]"], "void printSummary(int votes[2][NUM_CANDIDATES])"),
]

PROVIDED_SRC = r'''
int readFile(char *filename, char text[][256], int *size) {
    FILE *fp;
    int i;
    if ((fp = fopen(filename, "r")) == NULL)
        return 0;
    for (i = 0; fgets(text[i], 255, fp); i++)
        text[i][strlen(text[i])-1]='\0';
    *size = i;
    fclose(fp);
    return 1;
}
int writeFile(char *filename, char text[][256], int size){
    FILE *fp;
    int i;
    if ((fp = fopen(filename, "w")) == NULL)
        return 0;
    for (i = 0; i<size; i++)
        fprintf(fp, "%s\n", text[i]);
    fclose(fp);
    return 1;
}
'''

FORBIDDEN_CALLS = ["fopen", "freopen", "fclose", "fscanf", "fprintf", "fgets", "fputs", "fgetc",
                   "fputc", "getc", "putc", "fread", "fwrite", "fseek", "ftell", "rewind",
                   "remove", "rename", "tmpfile", "system", "popen", "open", "creat", "unlink"]

STRUCT_FIELDS = [
    ("studentVote", [r"\bchar\b[^;]*\bname\s*\[\s*31\s*\]", r"\bchar\b[^;]*\bid\s*\[\s*10\s*\]",
                     r"\bchar\b[^;]*\blastCode\b", r"\bchar\b[^;]*\blastNum\b"]),
    ("university", [r"\bchar\b[^;]*\btext\s*\[\s*100\s*\]\s*\[\s*256\s*\]", r"\bint\b[^;]*\bsize\b"]),
    ("output", [r"\bchar\b[^;]*\btext\s*\[\s*100\s*\]\s*\[\s*256\s*\]", r"\bint\b[^;]*\bsize\b"]),
]


def strip_literals(code):
    code = re.sub(r'"(\\.|[^"\\\n])*"', '""', code)
    return re.sub(r"'(\\.|[^'\\\n])*'", "''", code)


def preprocess(text, cc):
    """Comments removed and macros expanded (by the compiler's preprocessor), strings emptied."""
    no_inc = re.sub(r"^\s*#\s*include.*$", "", text.replace("\r\n", "\n"), flags=re.M)
    code = None
    if cc is not None:
        code = cc.preprocess(no_inc)
    if code is None:
        code = mini_cpp(no_inc)
    return strip_literals(code.replace("\r\n", "\n"))


def mini_cpp(text):
    """Used only when no compiler preprocessor is available: removes comments and
    directives and expands simple '#define NAME value' macros."""
    code = re.sub(r"/\*.*?\*/", " ", text, flags=re.S)
    code = re.sub(r"//[^\n]*", " ", code)
    code = code.replace("\\\n", " ")
    macros, out = {}, []
    for line in code.split("\n"):
        m = re.match(r"^\s*#\s*define\s+([A-Za-z_]\w*)(\(?)(.*)$", line)
        if m:
            if not m.group(2):
                macros[m.group(1)] = m.group(3).strip()
            out.append("")
        elif re.match(r"^\s*#", line):
            out.append("")
        else:
            out.append(line)
    code = "\n".join(out)
    for _ in range(10):
        new = re.sub(r"\b[A-Za-z_]\w*\b", lambda m: macros.get(m.group(0), m.group(0)), code)
        if new == code:
            break
        code = new
    return code


def prev_word(code, pos):
    m = re.search(r"(\w+)\s*\**\s*$", code[:pos])
    return m.group(1) if m else ""


def find_definition(code, name):
    for m in re.finditer(r"\b%s\s*\(" % re.escape(name), code):
        if prev_word(code, m.start()) not in TYPEWORDS:
            continue
        i, depth = m.end(), 1
        while i < len(code) and depth:
            depth += {"(": 1, ")": -1}.get(code[i], 0)
            i += 1
        params = code[m.end():i - 1]
        rest = re.match(r"\s*\{", code[i:])
        if not rest:
            continue
        j, depth = i + rest.end(), 1
        while j < len(code) and depth:
            depth += {"{": 1, "}": -1}.get(code[j], 0)
            j += 1
        head = re.split(r"[;{}]", code[:m.start()])[-1]
        words = [w for w in re.findall(r"\w+|\*", head) if w not in STORAGE]
        start = m.start() - len(head)
        return " ".join(words).replace(" *", "*"), params, start, j
    return None


def param_kind(p):
    k = _param_kind(re.sub(r"\bconst\b", " ", p))
    return ("const " + k) if re.search(r"\bconst\b", p) else k


def _param_kind(p):
    p = re.sub(r"\b(volatile|register|struct)\b", " ", p)
    p = " ".join(p.split())
    if p in ("", "void"):
        return "void"
    dims = [d.strip() for d in re.findall(r"\[([^\]]*)\]", p)]
    p = re.sub(r"\[[^\]]*\]", " ", p)
    ptr_to_array = re.search(r"\(\s*\*", p) is not None
    stars = p.count("*")
    p = p.replace("*", " ").replace("(", " ").replace(")", " ")
    words = p.split()
    if len(words) > 1 and words[-1] not in TYPEWORDS:
        words = words[:-1]
    if ptr_to_array:
        return " ".join(words) + "*" * stars + "".join("[%s]" % d for d in dims)
    kind = " ".join(words) + "*" * (stars + (1 if dims else 0))
    return kind + "".join("[%s]" % d for d in dims[1:])


def split_params(params):
    if not params.strip():
        return []
    parts, depth, cur = [], 0, ""
    for ch in params:
        if ch == "," and depth == 0:
            parts.append(cur)
            cur = ""
            continue
        depth += {"(": 1, ")": -1, "[": 1, "]": -1}.get(ch, 0)
        cur += ch
    parts.append(cur)
    return parts


def calls_of(code, name):
    n = 0
    for m in re.finditer(r"\b%s\s*\(" % re.escape(name), code):
        if prev_word(code, m.start()) not in TYPEWORDS:
            n += 1
    return n


def static_checks(code):
    vis, mandatory = [], []
    bad = []
    for name, ret, kinds, shown in REQUIRED:
        d = find_definition(code, name)
        if d is None:
            bad.append("Missing function: " + shown)
            continue
        got_kinds = [param_kind(p) for p in split_params(d[1])]
        if got_kinds == ["void"]:
            got_kinds = []
        if d[0] != ret or got_kinds != kinds:
            bad.append("Wrong signature of %s. It must be:" % name)
            bad.append(pre("  " + shown))
    vis.append(("Required function signatures", not bad, bad))
    if bad:
        mandatory.append("The required function signatures are mandatory.")

    pcode = strip_literals(PROVIDED_SRC)
    probs, mand, smand, spans = [], False, False, []
    for name in ("readFile", "writeFile"):
        mine, ref = find_definition(code, name), find_definition(pcode, name)
        if mine is None:
            probs.append("The provided function %s is missing." % name)
            mand = True
            continue
        spans.append(mine[2:4])
        if re.sub(r"\s", "", code[mine[2]:mine[3]]) != re.sub(r"\s", "", pcode[ref[2]:ref[3]]):
            probs.append("The provided function %s was changed. Copy it exactly from the assignment." % name)
            mand = True
    for sname, pats in STRUCT_FIELDS:
        m = re.search(r"typedef\s+struct\s*\w*\s*\{([^{}]*)\}\s*%s\s*;" % sname, code)
        if not m:
            probs.append("The struct %s from the skeleton is missing." % sname)
            smand = True
            continue
        for p in pats:
            if not re.search(p, m.group(1)):
                probs.append("A field of the struct %s was changed or removed (you may only add fields)." % sname)
                smand = True
                break
    vis.append(("Provided functions and structs are kept", not probs, probs))
    if mand:
        mandatory.append("readFile and writeFile must be used exactly as provided.")
    if smand:
        mandatory.append("The structs from the skeleton must be kept (you may only add fields).")

    rest = code
    for s, e in sorted(spans, reverse=True):
        rest = rest[:s] + " " + rest[e:]
    used = []
    if re.search(r"\bFILE\b", rest):
        used.append("FILE")
    for f in FORBIDDEN_CALLS:
        if re.search(r"\b%s\s*\(" % f, rest):
            used.append(f)
    fl = []
    if used:
        fl = ["Files may be used ONLY through readFile and writeFile.", "Found outside them: " + ", ".join(used)]
        mandatory.append("Files may be used only through readFile and writeFile.")
    vis.append(("Files are used only through readFile and writeFile", not used, fl))

    unused = [n for n, _, _, _ in REQUIRED if find_definition(code, n) and calls_of(code, n) == 0]
    ul = ["These required functions are defined but never called: " + ", ".join(unused)] if unused else []
    vis.append(("Required functions are really used", not unused, ul))
    if unused:
        mandatory.append("All five required functions must be called in the program.")
    return vis, mandatory


# ------------------------------------------------------------------ compiler
def run(cmd, **kw):
    try:
        p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=120, **kw)
        return p.returncode, p.stdout.decode("utf-8", "replace")
    except Exception as e:
        return -1, str(e)


class Compiler:
    def __init__(self, kind, path, env=None):
        self.kind, self.path, self.env = kind, path, env   # kind: "gcc" (gcc/clang) or "msvc"

    def compile(self, src, exe):
        """src and exe are file names inside BUILD (a folder with a plain English path)."""
        if self.kind == "msvc":
            return run(["cmd", "/c", "call", self.path, ">nul", "&&", "cl", "/nologo", "/TC", "/W3",
                        "/D_CRT_SECURE_NO_WARNINGS", src, "/Fe" + exe, "/link", "/STACK:%d" % STACK_LIMIT], cwd=BUILD)
        cmd = [self.path, "-std=gnu99", "-Wall", "-Wno-main", "-o", exe, src]
        if WIN:
            cmd.append("-Wl,--stack,%d" % STACK_LIMIT)
        elif MAC:
            cmd.append("-Wl,-stack_size,0x%x" % STACK_LIMIT)
        else:
            cmd.append("-lm")
        return run(cmd, env=self.env, cwd=BUILD)

    def preprocess(self, text):
        try:
            if self.kind == "msvc":
                with open(os.path.join(BUILD, "pp_input.c"), "w", encoding="utf-8") as f:
                    f.write(text)
                rc, out = run(["cmd", "/c", "call", self.path, ">nul", "&&", "cl", "/nologo", "/EP", "/TC", "pp_input.c"],
                              cwd=BUILD)
                return out if rc == 0 else None
            p = subprocess.run([self.path, "-E", "-P", "-x", "c", "-"], input=text.encode("utf-8", "replace"),
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60, env=self.env)
            return p.stdout.decode("utf-8", "replace") if p.returncode == 0 else None
        except Exception:
            return None


def candidates():
    seen = []

    def add(kind, path):
        if path and (kind, os.path.normcase(path)) not in [(k, os.path.normcase(p)) for k, p in seen]:
            seen.append((kind, path))

    for n in ("gcc", "cc", "clang"):
        w = shutil.which(n)
        add("gcc", os.path.abspath(w) if w else None)
    if WIN:
        pf = [os.environ.get(v) for v in ("ProgramFiles", "ProgramFiles(x86)", "ProgramW6432")]
        la = os.environ.get("LOCALAPPDATA", "")
        pats = []
        for base in [b for b in pf if b]:
            pats += [os.path.join(base, "JetBrains", "CLion*", "bin", "mingw", "bin", "gcc.exe"),
                     os.path.join(base, "CodeBlocks", "MinGW", "bin", "gcc.exe"),
                     os.path.join(base, "Dev-Cpp", "MinGW64", "bin", "gcc.exe"),
                     os.path.join(base, "mingw-w64", "*", "mingw64", "bin", "gcc.exe")]
        if la:
            pats += [os.path.join(la, "Programs", "CLion*", "bin", "mingw", "bin", "gcc.exe"),
                     os.path.join(la, "JetBrains", "Toolbox", "apps", "CLion", "*", "*", "bin", "mingw", "bin", "gcc.exe"),
                     os.path.join(la, "JetBrains", "Toolbox", "apps", "CLion*", "bin", "mingw", "bin", "gcc.exe"),
                     os.path.join(la, "Microsoft", "WinGet", "Packages", "*", "mingw64", "bin", "gcc.exe")]
        pats += [r"C:\msys64\ucrt64\bin\gcc.exe", r"C:\msys64\mingw64\bin\gcc.exe", r"C:\msys64\clang64\bin\clang.exe",
                 r"C:\MinGW\bin\gcc.exe", r"C:\mingw64\bin\gcc.exe", r"C:\TDM-GCC-64\bin\gcc.exe",
                 r"C:\Program Files\LLVM\bin\clang.exe"]
        for pat in pats:
            for p in sorted(glob.glob(pat), reverse=True):
                add("gcc", p)
        vswhere = os.path.join(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)"),
                               "Microsoft Visual Studio", "Installer", "vswhere.exe")
        if os.path.isfile(vswhere):
            rc, out = run([vswhere, "-all", "-products", "*", "-find", r"VC\Auxiliary\Build\vcvars64.bat"])
            for l in out.splitlines():
                if l.strip().lower().endswith("vcvars64.bat") and os.path.isfile(l.strip()):
                    add("msvc", l.strip())
    else:
        for pat in ("/opt/homebrew/bin/gcc-*", "/usr/local/bin/gcc-*"):
            for p in sorted(glob.glob(pat)):
                add("gcc", p)
    return seen


def pick_build_dir():
    """A folder with a plain English path: MinGW gcc often fails on paths with Hebrew letters."""
    import tempfile
    cands = [os.path.join(tempfile.gettempdir(), "ex2_pretests_build")]
    if WIN:
        cands.append(r"C:\ex2_pretests_build")
    for d in cands:
        if not all(ord(ch) < 128 for ch in d):
            continue
        try:
            shutil.rmtree(d, ignore_errors=True)
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, "w.tmp"), "w") as f:
                f.write("x")
            return d
        except Exception:
            continue
    d = os.path.join(WORK, "build")
    os.makedirs(d, exist_ok=True)
    return d


def find_compiler():
    with open(os.path.join(BUILD, "hello.c"), "w") as f:
        f.write("#include <stdio.h>\n#include <string.h>\nint main(void){printf(\"ok\\n\");return 0;}\n")
    for kind, path in candidates():
        env = None
        if kind == "gcc" and WIN:
            env = dict(os.environ)
            env["PATH"] = os.path.dirname(path) + os.pathsep + env.get("PATH", "")
        cc = Compiler(kind, path, env)
        exe = os.path.join(BUILD, "hello" + (".exe" if WIN else ""))
        rc, _ = cc.compile("hello.c", os.path.basename(exe))
        if rc == 0 and os.path.isfile(exe):
            try:
                p = subprocess.run([exe], stdout=subprocess.PIPE, timeout=30, env=env)
                if p.stdout.strip() == b"ok":
                    return cc
            except Exception:
                pass
    return None


# ------------------------------------------------------------------ running
def limits():
    try:
        import resource
        resource.setrlimit(resource.RLIMIT_STACK, (STACK_LIMIT, STACK_LIMIT))
    except Exception:
        pass


def run_program(exe, univs, folder, env):
    """-> (status, console bytes, {file: bytes or None}, extra files, seconds)"""
    if os.path.isdir(folder):
        shutil.rmtree(folder, ignore_errors=True)
    os.makedirs(folder)
    for u, lines in univs.items():
        with open(os.path.join(folder, "univ%02d.txt" % int(u)), "w", newline="\n") as f:
            f.write("".join(l + "\n" for l in lines))
    outp = os.path.join(folder, "console.txt")
    t0 = time.time()
    with open(outp, "wb") as fo:
        kw = {} if WIN else {"preexec_fn": limits}
        p = subprocess.Popen([exe], cwd=folder, stdin=subprocess.DEVNULL, stdout=fo,
                             stderr=subprocess.DEVNULL, env=env, **kw)
        try:
            rc = p.wait(timeout=RUN_TIMEOUT)
            if WIN and (rc < 0 or rc >= 0xC0000000):
                status = "crash, code 0x%08X" % (rc & 0xFFFFFFFF)
            elif rc < 0:
                status = "signal %d" % (-rc)
            else:
                status = "ok"
        except subprocess.TimeoutExpired:
            p.kill()
            p.wait()
            status = "timeout"
    secs = time.time() - t0
    with open(outp, "rb") as f:
        console = f.read(200000).replace(b"\r\n", b"\n")
    files = {}
    for name in OUT_FILES:
        fp = os.path.join(folder, name)
        files[name] = open(fp, "rb").read(200000).replace(b"\r\n", b"\n") if os.path.isfile(fp) else None
    allowed = set(OUT_FILES) | set("univ%02d.txt" % int(u) for u in univs) | {"console.txt"}
    extra = sorted(x for x in os.listdir(folder) if x not in allowed)
    return status, console, files, extra, secs


def first_diff(exp, got):
    e, g = exp.splitlines(True), got.splitlines(True)
    n = 0
    while n < len(e) and n < len(g) and e[n] == g[n]:
        n += 1
    return n, e, g


def show_input(univs):
    lines = ["Input files used (each line shown between |):"]
    for u in sorted(univs, key=int):
        ls = univs[u]
        lines.append(pre("univ%02d.txt (%d lines):" % (int(u), len(ls))))
        for l in ls[:12]:
            lines.append(pre("  |" + l + "|"))
        if len(ls) > 12:
            lines.append(pre("  ... (%d more lines)" % (len(ls) - 12)))
    return lines


def explain(t, result):
    status, console, files, extra, secs = result
    exp_console, exp_files = t["console"], t["files"]
    msg = []
    if status == "timeout":
        msg.append("Your program did not finish within %d seconds (maybe an endless loop)." % RUN_TIMEOUT)
    elif status != "ok":
        msg.append("Your program crashed (%s)." % status)
        msg.append("Common causes: reading or writing outside an array, or big arrays declared as")
        msg.append("local variables - declare the arrays of university/output static, as the assignment requires.")
    elif extra:
        msg.append("Your program created a file that is not allowed: %s" % ", ".join(extra))
        msg.append("Only 0.txt ... 9.txt and canceled.txt may be created.")
    else:
        diffs = []
        if norm_console(console) != norm_console(exp_console.encode()):
            diffs.append(("the console output", norm_console(exp_console.encode()).decode(),
                          norm_console(console).decode("utf-8", "replace")))
        for f in OUT_FILES:
            if files[f] is None:
                msg.append("The file %s was not created (all 11 files must be created, even empty ones)." % f)
                break
            if files[f] != exp_files[f].encode():
                diffs.append(("the file " + f, exp_files[f], files[f].decode("utf-8", "replace")))
                break
        for where, exp, got in diffs:
            n, e, g = first_diff(exp, got)
            msg.append("The first difference is in %s, line %d." % (where, n + 1))
            if n > 0:
                msg.append("The lines before it are correct:")
                for l in e[max(0, n - 2):n]:
                    msg.append(pre("  " + repr(l)))
            msg.append("Expected:")
            msg.append(pre("  " + (repr(e[n]) if n < len(e) else "(nothing - the output should end here)")))
            msg.append("Your output:")
            msg.append(pre("  " + (repr(g[n]) if n < len(g) else "(nothing - your output ends here)")))
    msg.append("What this test checks: " + t["hint"])
    msg.extend(show_input(t["univs"]))
    return msg


def loose(b):
    t = b.decode("utf-8", "replace").replace("\r", "")
    return [" ".join(l.split()) for l in t.split("\n") if l.strip()]


def part_score(got, exp):
    if got is None:
        return 0.0
    if got == exp:
        return 1.0
    return SPACING_CREDIT if loose(got) == loose(exp) else 0.0


def matching_blocks(a, b):
    """difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks(), without the final dummy."""
    import difflib
    return [m for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks() if m.size]


def norm_console(b):
    t = b.decode("utf-8", "replace") if isinstance(b, bytes) else b
    lines = t.split("\n")
    try:
        h = lines.index("=====================")
        e = lines.index(SEP, h + 1)
        lines = lines[:h + 1] + lines[e:]
    except ValueError:
        pass
    t = "\n".join(lines)
    return re.sub(r"\b(\d+) votes?\b", r"\1 votes", t).encode()


def console_score(got, exp):
    got, exp = norm_console(got), norm_console(exp)
    if got == exp:
        return 1.0
    gr = got.decode("utf-8", "replace").replace("\r", "").split("\n")
    er = exp.decode("utf-8", "replace").split("\n")
    gl = [" ".join(l.split()) for l in gr]
    el = [" ".join(l.split()) for l in er]
    pts = 0.0
    for a, b, size in matching_blocks(el, gl):
        for k in range(size):
            pts += 1.0 if er[a + k] == gr[b + k] else SPACING_CREDIT
    return min(pts / float(max(len(er), len(gr))), 0.99)


def files_score(files, exp_files):
    tot = got_pts = 0.0
    wrong = []
    for f in OUT_FILES:
        w = CANCELED_SHARE if f == "canceled.txt" else (1 - CANCELED_SHARE) / 10.0
        exp = exp_files[f].encode()
        ps = part_score(files[f], exp)
        if ps < 1.0:
            wrong.append(f)
        if exp == b"" and ps == 1.0:
            continue
        tot += w
        got_pts += w * ps
    return (got_pts / tot if tot else 1.0), wrong


def run_score(t, result):
    status, console, files, extra, secs = result
    if status != "ok" or extra:
        return 0.0, []
    c = console_score(console, t["console"].encode())
    fs, wrong = files_score(files, t["files"])
    score = CONSOLE_SHARE * c + (1 - CONSOLE_SHARE) * fs
    if c in (1.0, 0.0):
        cw = {1.0: "correct", 0.0: "wrong"}[c]
    else:
        cw = "partly correct (%d%% of it)" % round(100 * c)
    fw = "correct" if not wrong else "%d%% - wrong or missing: %s" % (int(100 * fs), ", ".join(wrong))
    summ = ["Console output (%d%% of this test): %s." % (round(100 * CONSOLE_SHARE), cw),
            "The 11 output files (%d%% of this test): %s." % (round(100 * (1 - CONSOLE_SHARE)), fw),
            "Score of this test: %d%%." % int(100 * score)]
    return score, summ


def console_format_checks(vis_runs):
    out = []
    for title, fn in (("Console format: title and separators", console_header_problem),
                      ("Console format: election results and separators", console_summary_problem)):
        msg = []
        for t, r in vis_runs:
            status = r[0]
            if status != "ok":
                msg = ["Your program did not finish normally in the test '%s' (%s)." % (t["name"], status)]
                break
            p = fn(r[1].decode("utf-8", "replace"))
            if p:
                msg = ["In the test '%s':" % t["name"]] + p + \
                      ["This check looks only at the format of the console output, not at the numbers."]
                break
        out.append((title, 0.0 if msg else 1.0, msg))
    return out


# --------------------------------------------------------------------- main
def find_source():
    if len(sys.argv) > 1:
        p = os.path.abspath(sys.argv[1])
        return os.path.join(p, "ex2.c") if os.path.isdir(p) else p
    for d in (os.path.dirname(os.path.abspath(sys.argv[0])), os.getcwd()):
        p = os.path.join(d, "ex2.c")
        if os.path.isfile(p):
            return p
    return None


def label(sc):
    if sc >= 1:
        return "[PASS] "
    if sc <= 0:
        return "[FAIL] "
    return "[PARTIAL %d%%] " % int(round(100 * sc))


def main():
    global WORK, BUILD
    say("=" * 70)
    say("Exercise 2 - local pre-tests (the same checks as the VPL pre-tests)")
    say("=" * 70)
    src = find_source()
    if src is None or not os.path.isfile(src):
        say("ex2.c was not found.")
        say("Put this file in the same folder as your ex2.c and run it again,")
        say("or give the path:  python pretests.py <path of ex2.c>")
        return None
    folder = os.path.dirname(src)
    say("Source file: " + src)
    WORK = os.path.join(folder, "pretests_work")
    shutil.rmtree(WORK, ignore_errors=True)
    os.makedirs(WORK, exist_ok=True)
    BUILD = pick_build_dir()

    cc = find_compiler()
    exe, env = None, None
    if cc is not None:
        say("Compiler: " + cc.path)
        env = cc.env
    else:
        say("No C compiler was found (gcc / clang / MinGW of CLion / Visual Studio).")
        say("You can test the program you built in your IDE instead (build it from this ex2.c first).")
        try:
            ans = input("Path of your compiled program (or Enter to stop): ").strip().strip('"').strip("'")
        except EOFError:
            ans = ""
        if not ans or not os.path.isfile(ans):
            say("No program to test.")
            return None
        exe = os.path.abspath(ans)
        say("Testing the program: " + exe)
        say("NOTE: make sure it was built from this ex2.c (the code checks below read ex2.c).")
    say("")

    text = open(src, encoding="utf-8", errors="replace").read()
    vis, mandatory = static_checks(preprocess(text, None if os.environ.get("PRETESTS_NO_CPP") else cc))

    comp = ""
    if cc is not None:
        shutil.copyfile(src, os.path.join(BUILD, "ex2.c"))
        exe = os.path.join(BUILD, "ex2_pretests" + (".exe" if WIN else ""))
        rc, comp = cc.compile("ex2.c", os.path.basename(exe))
        if rc != 0 or not os.path.isfile(exe):
            block("ERROR: Compilation failed.", [pre(l) for l in comp[:3000].splitlines()] +
                  ["Fix this and run the pre-tests again."])
            return None

    vis_rt, vis_runs = [], []
    slow = []
    for i, t in enumerate(DATA["tests"]):
        r = run_program(exe, t["univs"], os.path.join(WORK, "test%d" % (i + 1)), env)
        sc, summ = run_score(t, r)
        vis_rt.append((t["name"], sc, [] if sc >= 1 else summ + explain(t, r)))
        vis_runs.append((t, r))
        if r[0] == "ok" and r[4] > RUN_TIMEOUT_VPL:
            slow.append("%s (%.1f s)" % (t["name"], r[4]))
        tf = os.path.join(WORK, "test%d" % (i + 1))
        with open(os.path.join(tf, "expected_console.txt"), "w", newline="\n") as f:
            f.write(t["console"])
        for name in OUT_FILES:
            with open(os.path.join(tf, "expected_" + name), "w", newline="\n") as f:
                f.write(t["files"][name])
    vis_rt += console_format_checks(vis_runs)
    visible = [(ti, float(ok), msg) for ti, ok, msg in vis + vis_rt]
    tw = sum(WEIGHTS[x[0]] for x in visible)
    ratio = sum(WEIGHTS[x[0]] * x[1] for x in visible) / float(tw)

    if comp.strip():
        block("Compiler warnings (not graded)", [pre(l) for l in comp[:1500].splitlines()])
        say("")
    for title, sc, msg in visible:
        block(label(sc) + title, [] if sc >= 1 else msg)
    say("")
    score = 0 if mandatory else 100 * ratio
    lines = list(mandatory)
    if mandatory:
        lines.append("Because of this the grade will be 0 until it is fixed.")
    if slow:
        lines.append("WARNING: on VPL each run may take at most %d seconds. These runs took longer here: %s"
                     % (RUN_TIMEOUT_VPL, ", ".join(slow)))
    lines += ["Score of the visible checks: %d out of 100" % int(round(score)),
              "This is NOT your final grade. The final grade includes more tests (not in this file).",
              "The input and output files of each test are in: " + WORK]
    block("Summary", lines)
    return score


if __name__ == "__main__":
    WORK = None
    BUILD = None
    try:
        main()
    except Exception as e:
        say("Unexpected error in the pre-tests script: %r" % e)
    if WORK and os.path.isdir(os.path.dirname(WORK)):
        try:
            with open(os.path.join(os.path.dirname(WORK), "pretests_report.txt"), "w", encoding="utf-8") as f:
                f.write("\n".join(report) + "\n")
        except Exception:
            pass
    if sys.stdin is not None and sys.stdin.isatty() and (WIN or MAC):
        try:
            input("\nPress Enter to close...")
        except Exception:
            pass
