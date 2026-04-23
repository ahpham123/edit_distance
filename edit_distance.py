import tkinter as tk
from tkinter import font as tkfont


# ── Algorithm ────────────────────────────────────────────────────────────────

def edit_distance(s1: str, s2: str):
    """Return (distance, dp_matrix) using standard Levenshtein."""
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i - 1][j],    # delete
                                   dp[i][j - 1],    # insert
                                   dp[i - 1][j - 1])  # replace
    return dp[m][n], dp


def traceback(s1: str, s2: str, dp):
    """Produce two aligned strings showing the edit operations."""
    i, j = len(s1), len(s2)
    a1, a2, ops = [], [], []

    while i > 0 or j > 0:
        if i > 0 and j > 0 and dp[i][j] == dp[i - 1][j - 1] and s1[i-1] == s2[j-1]:
            a1.append(s1[i - 1]); a2.append(s2[j - 1]); ops.append('|')
            i -= 1; j -= 1
        elif i > 0 and j > 0 and dp[i][j] == dp[i - 1][j - 1] + 1:
            a1.append(s1[i - 1]); a2.append(s2[j - 1]); ops.append('R')
            i -= 1; j -= 1
        elif i > 0 and dp[i][j] == dp[i - 1][j] + 1:
            a1.append(s1[i - 1]); a2.append('-'); ops.append('D')
            i -= 1
        else:
            a1.append('-'); a2.append(s2[j - 1]); ops.append('I')
            j -= 1

    return ''.join(reversed(a1)), ''.join(reversed(a2)), ''.join(reversed(ops))


def format_matrix(s1: str, s2: str, dp) -> str:
    """Pretty-print the DP table."""
    header_cols = ['', ''] + list(s2)
    col_w = 3

    lines = []
    # column header
    lines.append(' '.join(f"{c:>{col_w}}" for c in header_cols))
    # row 0
    lines.append(' '.join(f"{'':>{col_w}}" if k == 0 else f"{dp[0][k-1]:>{col_w}}"
                          for k in range(len(s2) + 2)).replace(
        '  ' + f"{'':>{col_w}}", '   ', 1))

    # rebuild properly
    lines = []
    row_labels = [''] + list(s1)
    # header row
    hdr = f"{'':>{col_w}} {'':>{col_w}}"
    for ch in s2:
        hdr += f" {ch:>{col_w}}"
    lines.append(hdr)

    for i, label in enumerate(row_labels):
        row = f"{label:>{col_w}} "
        for j in range(len(s2) + 1):
            row += f" {dp[i][j]:>{col_w}}"
        lines.append(row)

    return '\n'.join(lines)


# ── GUI ───────────────────────────────────────────────────────────────────────

class App(tk.Tk):
    BG        = "#0d0f1a"
    PANEL     = "#13162a"
    ACCENT    = "#6ee7f7"
    ACCENT2   = "#f76edc"
    TEXT      = "#e8eaf6"
    MUTED     = "#8890b5"
    BORDER    = "#252944"
    MATCH_BG  = "#1a3a2a"
    MATCH_FG  = "#5effa0"
    SUB_BG    = "#3a1a2a"
    SUB_FG    = "#ff7eb3"
    INS_BG    = "#1a2a3a"
    INS_FG    = "#7eb3ff"
    DEL_BG    = "#3a2a1a"
    DEL_FG    = "#ffa07e"

    def __init__(self):
        super().__init__()
        self.title("Edit Distance Demonstration")
        self.configure(bg=self.BG)
        self.resizable(True, True)
        self.minsize(700, 520)
        self._build()

    # ── layout ──

    def _build(self):
        self.columnconfigure(0, weight=1)
        self.rowconfigure(3, weight=1)

        # ── title ──
        title_frame = tk.Frame(self, bg=self.BG)
        title_frame.grid(row=0, column=0, pady=(28, 4), padx=32, sticky="ew")

        mono = tkfont.Font(family="Courier New", size=11, weight="bold")
        display = tkfont.Font(family="Courier New", size=22, weight="bold")

        tk.Label(title_frame, text="⟨ EDIT DISTANCE ⟩",
                 bg=self.BG, fg=self.ACCENT,
                 font=display).pack()
        tk.Label(title_frame, text="D E M O N S T R A T I O N",
                 bg=self.BG, fg=self.MUTED,
                 font=tkfont.Font(family="Courier New", size=10,
                                  weight="bold")).pack()

        # ── divider ──
        tk.Frame(self, bg=self.BORDER, height=1).grid(
            row=1, column=0, sticky="ew", padx=32, pady=(8, 0))

        # ── input panel ──
        input_frame = tk.Frame(self, bg=self.PANEL,
                               highlightbackground=self.BORDER,
                               highlightthickness=1)
        input_frame.grid(row=2, column=0, padx=32, pady=18, sticky="ew")
        input_frame.columnconfigure((0, 1), weight=1)

        tk.Label(input_frame,
                 text="Please input two words for the edit distance:",
                 bg=self.PANEL, fg=self.TEXT,
                 font=tkfont.Font(family="Courier New", size=11)).grid(
            row=0, column=0, columnspan=2, pady=(14, 10), padx=20)

        entry_style = dict(bg="#090b18", fg=self.ACCENT,
                           insertbackground=self.ACCENT,
                           relief="flat",
                           highlightbackground=self.BORDER,
                           highlightcolor=self.ACCENT,
                           highlightthickness=1,
                           font=tkfont.Font(family="Courier New", size=14),
                           width=16)

        lbl_style = dict(bg=self.PANEL, fg=self.MUTED,
                         font=tkfont.Font(family="Courier New", size=9,
                                          weight="bold"))

        tk.Label(input_frame, text="WORD  1", **lbl_style).grid(
            row=1, column=0, sticky="s")
        tk.Label(input_frame, text="WORD  2", **lbl_style).grid(
            row=1, column=1, sticky="s")

        self.e1 = tk.Entry(input_frame, **entry_style)
        self.e1.grid(row=2, column=0, padx=24, pady=(4, 14), ipady=6)

        self.e2 = tk.Entry(input_frame, **entry_style)
        self.e2.grid(row=2, column=1, padx=24, pady=(4, 14), ipady=6)

        btn_frame = tk.Frame(input_frame, bg=self.PANEL)
        btn_frame.grid(row=3, column=0, columnspan=2, pady=(0, 16))

        btn_style = dict(relief="flat", cursor="hand2", bd=0,
                         font=tkfont.Font(family="Courier New", size=10,
                                          weight="bold"),
                         padx=22, pady=7)

        tk.Button(btn_frame, text="▶  COMPUTE",
                  bg=self.ACCENT, fg=self.BG,
                  activebackground="#a0f4ff", activeforeground=self.BG,
                  command=self._compute,
                  **btn_style).pack(side="left", padx=8)

        tk.Button(btn_frame, text="✕  CLEAR",
                  bg=self.BORDER, fg=self.MUTED,
                  activebackground="#3a3f6e", activeforeground=self.TEXT,
                  command=self._clear,
                  **btn_style).pack(side="left", padx=8)

        self.e1.bind("<Return>", lambda _: self._compute())
        self.e2.bind("<Return>", lambda _: self._compute())

        # ── output ──
        out_frame = tk.Frame(self, bg=self.BG)
        out_frame.grid(row=3, column=0, padx=32, pady=(0, 24), sticky="nsew")
        out_frame.columnconfigure(0, weight=1)
        out_frame.rowconfigure(0, weight=1)

        self.out = tk.Text(out_frame, bg=self.PANEL, fg=self.TEXT,
                           relief="flat",
                           highlightbackground=self.BORDER,
                           highlightthickness=1,
                           font=tkfont.Font(family="Courier New", size=11),
                           state="disabled", wrap="none",
                           padx=16, pady=12)
        self.out.grid(row=0, column=0, sticky="nsew")

        sb_y = tk.Scrollbar(out_frame, orient="vertical",
                            command=self.out.yview,
                            bg=self.PANEL, troughcolor=self.BG)
        sb_y.grid(row=0, column=1, sticky="ns")
        sb_x = tk.Scrollbar(out_frame, orient="horizontal",
                             command=self.out.xview,
                             bg=self.PANEL, troughcolor=self.BG)
        sb_x.grid(row=1, column=0, sticky="ew")
        self.out.configure(yscrollcommand=sb_y.set,
                           xscrollcommand=sb_x.set)

        # colour tags
        self.out.tag_configure("head",   foreground=self.ACCENT,
                               font=tkfont.Font(family="Courier New",
                                                size=11, weight="bold"))
        self.out.tag_configure("dist",   foreground=self.ACCENT2,
                               font=tkfont.Font(family="Courier New",
                                                size=13, weight="bold"))
        self.out.tag_configure("match",  background=self.MATCH_BG,
                               foreground=self.MATCH_FG)
        self.out.tag_configure("sub",    background=self.SUB_BG,
                               foreground=self.SUB_FG)
        self.out.tag_configure("ins",    background=self.INS_BG,
                               foreground=self.INS_FG)
        self.out.tag_configure("del_",   background=self.DEL_BG,
                               foreground=self.DEL_FG)
        self.out.tag_configure("muted",  foreground=self.MUTED)
        self.out.tag_configure("legend_match", foreground=self.MATCH_FG)
        self.out.tag_configure("legend_sub",   foreground=self.SUB_FG)
        self.out.tag_configure("legend_ins",   foreground=self.INS_FG)
        self.out.tag_configure("legend_del",   foreground=self.DEL_FG)

    # ── helpers ──

    def _write(self, text, tag=None):
        self.out.configure(state="normal")
        if tag:
            self.out.insert("end", text, tag)
        else:
            self.out.insert("end", text)
        self.out.configure(state="disabled")

    def _clear_output(self):
        self.out.configure(state="normal")
        self.out.delete("1.0", "end")
        self.out.configure(state="disabled")

    # ── actions ──

    def _clear(self):
        self.e1.delete(0, "end")
        self.e2.delete(0, "end")
        self._clear_output()

    def _compute(self):
        s1 = self.e1.get().strip()
        s2 = self.e2.get().strip()

        self._clear_output()

        if not s1 or not s2:
            self._write("  ⚠  Please enter two non-empty words.\n", "muted")
            return

        dist, dp = edit_distance(s1, s2)
        a1, a2, ops = traceback(s1, s2, dp)
        mat = format_matrix(s1, s2, dp)

        # ── Matrix ──
        self._write("\n  ┌─ DISTANCE MATRIX ", "head")
        self._write("─" * 42 + "\n", "head")
        for line in mat.splitlines():
            self._write("  │  " + line + "\n")
        self._write("  └" + "─" * 59 + "\n\n", "head")

        # ── Distance ──
        self._write("  ✦  Edit Distance:  ", "head")
        self._write(str(dist) + "\n\n", "dist")

        # ── Alignment ──
        self._write("  ┌─ ALIGNMENT ", "head")
        self._write("─" * 47 + "\n", "head")
        self._write("  │\n")
        self._write("  │  Word 1:  ", "muted")
        for ch in a1:
            self._write(ch, "muted")
        self._write("\n  │  Ops:     ", "muted")
        for op in ops:
            tag = {"│": "match", "R": "sub", "I": "ins", "D": "del_"}.get(op, None)
            self._write(op, tag)
        self._write("\n  │  Word 2:  ", "muted")
        for ch in a2:
            self._write(ch, "muted")
        self._write("\n  │\n")

        # legend
        self._write("  │  Legend:  ", "muted")
        self._write("│", "match"); self._write(" match  ", "legend_match")
        self._write("R", "sub");   self._write(" replace  ", "legend_sub")
        self._write("I", "ins");   self._write(" insert  ", "legend_ins")
        self._write("D", "del_");  self._write(" delete\n", "legend_del")
        self._write("  └" + "─" * 59 + "\n", "head")

        self.out.see("1.0")


if __name__ == "__main__":
    App().mainloop()