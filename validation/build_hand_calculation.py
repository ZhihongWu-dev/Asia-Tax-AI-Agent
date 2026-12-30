#!/usr/bin/env python
"""Builds validation/hand_calculation.xlsx: four cases recomputed by hand from the law, set against the program's figures.

  python validation/build_hand_calculation.py

Every client fact and every legal value is an input cell (blue) with its source and, for the law, the verbatim text;
every step is an Excel formula, so changing a fact or a rate recomputes the sheet. The program's figures are read from
validation/program_results.json (where they came from is recorded there; written by validation/program_results.py); the
hand calculation never reads them.
The workbook needs a recalculation after it is written (Excel does it on opening; LibreOffice headless for checks)."""
import json
import math
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

HERE = Path(__file__).resolve().parent
PROG = json.loads((HERE / "program_results.json").read_text(encoding="utf-8"))
OUT = HERE / "hand_calculation.xlsx"

ARIAL = "Arial"
BLUE, BLACK, GREEN, GREY = "0000FF", "000000", "008000", "595959"
AMT = '#,##0;(#,##0);"-"'
FMT = {"amt": AMT, "amt2": '#,##0.00;(#,##0.00);"-"', "pct": "0.000%", "p100": "0.000000", "n4": "0.0000", "int": "0", "text": "@"}
HEAD_FILL = PatternFill("solid", fgColor="D9E1F2")
SECTION_FILL = PatternFill("solid", fgColor="F2F2F2")
THIN = Border(bottom=Side(style="thin", color="BFBFBF"))
WIDTHS = {"A": 6, "B": 56, "C": 18, "D": 16, "E": 46, "F": 72, "G": 11, "H": 10}


def font(color=BLACK, bold=False, size=10, italic=False):
    return Font(name=ARIAL, color=color, bold=bold, size=size, italic=italic)


class Sheet:
    """One case: a calculation table (Ref, Item, Value, Unit, Basis, Text of the law) and a results table."""

    def __init__(self, wb, name, title, subtitle):
        self.ws = wb.create_sheet(name)
        self.name, self.cells, self.r = name, {}, 1
        for col, w in WIDTHS.items():
            self.ws.column_dimensions[col].width = w
        self.put(1, title, font(bold=True, size=14))
        self.r = 2
        self.put(1, subtitle, font(color=GREY), wrap=True, merge=6, lines=self.lines(subtitle, 190))
        self.r = 4
        for i, h in enumerate(("Ref", "Item", "Value", "Unit", "Basis", "Text of the law (verbatim)"), 1):
            self.put(i, h, font(bold=True), fill=HEAD_FILL)
        self.ws.freeze_panes = "A5"
        self.r = 5
        self.results_rows = []

    @staticmethod
    def lines(text, width):
        return max(1, math.ceil(len(text or "") / width))

    def put(self, col, value, f=None, fmt=None, wrap=False, fill=None, merge=None, lines=1):
        c = self.ws.cell(row=self.r, column=col, value=value)
        c.font = f or font()
        c.alignment = Alignment(wrap_text=wrap, vertical="top")
        if fmt:
            c.number_format = fmt
        if fill:
            c.fill = fill
        if merge:
            self.ws.merge_cells(start_row=self.r, start_column=col, end_row=self.r, end_column=col + merge - 1)
        if lines > 1:
            self.ws.row_dimensions[self.r].height = 13 * lines
        return c

    def section(self, text):
        self.r += 1
        for col in range(1, 7):
            self.put(col, text if col == 2 else None, font(bold=True), fill=SECTION_FILL)
        self.r += 1

    def resolve(self, formula):
        out = formula
        for key in sorted(self.cells, key=len, reverse=True):
            out = out.replace("{%s}" % key, self.cells[key])
        assert "{" not in out, "unresolved reference in %s" % formula
        return out

    def row(self, key, label, value, unit="", fmt="amt", basis="", law="", kind="calc"):
        """kind: fact (client input), law (legal value), calc (formula). A formula is a string starting with = and may name
        earlier rows as {key}."""
        is_formula = isinstance(value, str) and value.startswith("=")
        color = BLACK if is_formula else BLUE
        self.put(1, key, font(color=GREY))
        self.put(2, label, wrap=True)
        self.put(3, self.resolve(value) if is_formula else value, font(color=color), FMT[fmt])
        self.put(4, unit, font(color=GREY))
        self.put(5, basis, font(color=GREY), wrap=True)
        self.put(6, law, font(color=GREY, italic=True), wrap=True)
        n = max(self.lines(label, 62), self.lines(basis, 50), self.lines(law, 80))
        if n > 1:
            self.ws.row_dimensions[self.r].height = 13 * n
        for col in range(1, 7):
            self.ws.cell(row=self.r, column=col).border = THIN
        self.cells[key] = "C%d" % self.r
        self.r += 1

    def results(self, rows, source):
        """rows: (ref, figure, hand key, program value, fmt, tolerance)."""
        self.r += 1
        self.put(2, "Results: hand calculation against the program", font(bold=True, size=12))
        self.r += 1
        heads = ("Ref", "Figure", "Hand calculation", "Program", "Difference", "Program source", "Check", "Tolerance")
        for i, h in enumerate(heads, 1):
            self.put(i, h, font(bold=True), fill=HEAD_FILL)
        self.r += 1
        for ref, figure, key, prog, fmt, tol in rows:
            hand = self.cells[key]
            self.put(1, ref, font(color=GREY))
            self.put(2, figure, wrap=True)
            self.put(3, "=%s" % hand, font(), FMT[fmt])
            self.put(4, prog, font(color=BLUE), FMT[fmt])
            self.put(5, "=C%d-D%d" % (self.r, self.r), font(), FMT["p100"] if fmt in ("p100", "n4") else FMT["amt2"])
            self.put(6, source, font(color=GREY), wrap=True)
            self.put(7, '=IF(ABS(E{0})<=H{0},"match","DIFFERENT")'.format(self.r), font(bold=True))
            self.put(8, tol, font(color=BLUE), FMT["p100"] if tol < 1 else AMT)
            self.ws.row_dimensions[self.r].height = 13 * max(self.lines(figure, 62), self.lines(source, 80))
            self.results_rows.append((figure, self.r))
            self.r += 1


def jp_sg(wb):
    p = PROG["jp_sg"]["figures"]
    s = Sheet(wb, "JP-SG dividend", "Case 1: Japan to Singapore dividend (the delivered report, CASE-20261125-a1b2c3)",
              "Hanazono Seimitsu K.K. (Japan) pays a dividend of JPY 200 million on 25 December 2026 to its sole shareholder, Ms LIM Mei Ling, "
              "resident in Singapore. Plan A: she moves the shares into her Singapore holding company, Lim Family Holdings Pte. Ltd., which then "
              "receives the dividends and pays them on to her.")
    s.section("Facts stated by the client")
    s.row("F1", "Dividend of 25 December 2026", 200000000, "JPY", basis="Client (intake facts.json: amount)", kind="fact")
    s.row("F2", "Dividend of June 2026", 300000000, "JPY", basis="Client (past payment of June 2026, JPY 45 million withheld at 15%)", kind="fact")
    s.row("F3", "Ms Lim's shareholding in Hanazono", 1, "", "pct", "Client: sole shareholder since March 2018", kind="fact")
    s.row("F4", "Hanazono's corporate tax rate", 0.232, "", "pct", "Client (facts.json payment.payer_tax_rate): Japanese corporation tax", kind="fact")
    s.row("F5", "Net assets of Hanazono at 31 March 2026, taken as the value of the shares", 2400000000, "JPY",
          basis="Client: audited net assets; no independent valuation exists", kind="fact")
    s.row("F6", "Cost of the shares (March 2018)", 600000000, "JPY", basis="Client", kind="fact")
    s.row("F7", "Share moved into Lim Family Holdings", 1, "", "pct", "Plan A", kind="fact")
    s.row("F8", "Months Lim Family Holdings had held the shares at the end of this dividend's accounting period, if moved first", 0, "months", "int",
          "Plan A: moved in December 2026; the last accounting period ended on 31 March 2026 (the client: the year ends on 31 March)", kind="fact")
    s.row("F9", "Months it has held them at the end of the later dividends' accounting period", 15, "months", "int",
          "25 December 2026 to 31 March 2028, the first accounting period that qualifies; at 31 March 2027 only 3 months, so a dividend of June 2027 for that year still bears 15%", kind="fact")

    s.section("Law")
    s.row("L1", "Japan: withholding tax on dividends paid to a non-resident", 0.20, "", "pct", "Income Tax Act art. 212(1), art. 213(1)(i)",
          "前条第一項に規定する国内源泉所得（次号及び第三号に掲げるものを除く。）　その金額（次に掲げる国内源泉所得については、それぞれ次に定める金額）に百分の二十の税率を乗じて計算した金額", "law")
    s.row("L2", "Japan: special income tax for reconstruction, on the income tax withheld", 0.021, "", "pct",
          "Act on Special Measures for Reconstruction Funding art. 28(2)", "百分の二・一の税率を乗じて計算した金額とする", "law")
    s.row("L3", "Treaty cap on Japanese tax on dividends, all other cases", 0.15, "", "pct", "Japan-Singapore treaty art. 10(2)(b)",
          "15 per cent of the gross amount of the dividends in all other cases", "law")
    s.row("L4", "Treaty cap where the beneficial owner is a company holding at least 25%", 0.05, "", "pct", "Japan-Singapore treaty art. 10(2)(a)",
          "5 per cent of the gross amount of the dividends if the beneficial owner is a company which owns at least 25 per cent of the voting "
          "shares of the company paying the dividends", "law")
    s.row("L5", "Voting shares the company must hold for L4", 0.25, "", "pct", "Japan-Singapore treaty art. 10(2)(a)",
          "owns at least 25 per cent of the voting shares of the company paying the dividends", "law")
    s.row("L6", "Holding period for L4", 6, "months", "int", "Japan-Singapore treaty art. 10(2)(a)",
          "during the period of six months immediately before the end of the accounting period for which the distribution of profits takes place", "law")
    s.row("L7", "Singapore: tax on foreign-sourced income received by a resident individual (exempt)", 0, "", "pct", "Income Tax Act 1947 s13(7A)",
          "There is exempt from tax any income arising from sources outside Singapore and received in Singapore", "law")
    s.row("L8", "Singapore: a company's foreign dividends are exempt where the headline rate of the source territory is at least", 0.15, "", "pct",
          "Income Tax Act 1947 s13(8), s13(9)(b)",
          "levied under the law of the territory from which the income is received on any gains or profits from any trade or business carried on "
          "by any company in that territory at that time is not less than 15%", "law")
    s.row("L9", "Singapore corporate tax (only if the exemption fails)", 0.17, "", "pct", "Income Tax Act 1947 s43(1)",
          "tax at the rate of 17% on every dollar of the chargeable income thereof", "law")
    s.row("L10", "Singapore: tax on dividends paid by a Singapore resident company (one-tier, exempt)", 0, "", "pct", "Income Tax Act 1947 s13(1)(za)",
          "any dividends paid on or after 1 January 2008 by any company resident in Singapore", "law")
    s.row("L11", "Japan: tax on a non-resident's gain on shares of a Japanese company", 0.15, "", "pct", "Special Taxation Measures Act art. 37-12(1)",
          "百分の十五に相当する金額に相当する所得税を課する", "law")
    s.row("L12", "Japan taxes that gain if the non-resident held at least", 0.25, "", "pct", "Income Tax Act art. 161(1); Order art. 281(1), (6)",
          "発行済株式又は出資（次号及び次項において「発行済株式等」という。）の総数又は総額の百分の二十五以上に相当する数又は金額の株式又は出資", "law")
    s.row("L13", "... and transferred at least", 0.05, "", "pct", "Order art. 281(6)",
          "発行済株式等の総数又は総額の百分の五以上に相当する数又は金額の株式又は出資の譲渡をしたこと", "law")
    s.row("L14", "Japan: reconstruction surtax on that income tax", 0.021, "", "pct", "Act on Special Measures for Reconstruction Funding art. 13",
          "基準所得税額に百分の二・一の税率を乗じて計算した金額とする", "law")
    s.row("L15", "Treaty: Japan keeps the right to tax the gain if the alienator held at least", 0.25, "", "pct", "Japan-Singapore treaty art. 13(4)(b)(i)",
          "gains derived by a resident of a Contracting State from the alienation of shares of a company being a resident of the other Contracting "
          "State may be taxed in that other Contracting State, if: (i) shares held or owned by the alienator ... amount to at least 25 per cent of "
          "the entire share capital of such company", "law")
    s.row("L16", "... and alienated at least", 0.05, "", "pct", "Japan-Singapore treaty art. 13(4)(b)(ii)",
          "(ii) the total of the shares alienated by the alienator and such related persons during that taxable year ... amounts to at least 5 per "
          "cent of the entire share capital of such company", "law")

    s.section("Today: Hanazono pays Ms Lim")
    s.row("C1", "Japanese rate without the treaty", "={L1}*(1+{L2})", "", "pct", "L1 plus the 2.1% surtax")
    s.row("C2", "Treaty cap for an individual", "={L3}", "", "pct", "Art. 10(2)(a) is for companies only, so 10(2)(b)")
    s.row("C3", "Rate charged", "=MIN({C1},{C2})", "", "pct", "The treaty caps the Japanese tax")
    s.row("C4", "Japanese tax", "={F1}*{C3}", "JPY")
    s.row("C5", "Singapore tax", "=({F1}-{C4})*{L7}", "JPY", basis="Exempt (L7)")
    s.row("C6", "Total tax on the dividend today", "={C4}+{C5}", "JPY")

    s.section("Plan A: Hanazono pays Lim Family Holdings, which pays Ms Lim (later dividends)")
    s.row("C7", "Reduced treaty rate available?", '=IF(AND({F3}*{F7}>={L5},{F9}>={L6}),"yes","no")', "", "text",
          "A company holding 100% through the six months before the end of the accounting period (L5, L6)")
    s.row("C8", "Rate charged", '=MIN({C1},IF({C7}="yes",{L4},{L3}))', "", "pct")
    s.row("C9", "Japanese tax", "={F1}*{C8}", "JPY")
    s.row("C10", "Singapore exemption of the company's dividend?", '=IF({F4}>={L8},"yes","no")', "", "text", "Japan's rate (F4) against 15%")
    s.row("C11", "Singapore tax on Lim Family Holdings", '=IF({C10}="yes",0,({F1}-{C9})*{L9})', "JPY")
    s.row("C12", "Singapore tax on its dividend to Ms Lim", "=({F1}-{C9}-{C11})*{L10}", "JPY", basis="One-tier, exempt (L10)")
    s.row("C13", "Total tax on a dividend under Plan A", "={C9}+{C11}+{C12}", "JPY")
    s.row("C14", "Saving per dividend", "={C6}-{C13}", "JPY")

    s.section("One-off cost: moving the shares into Lim Family Holdings")
    s.row("C15", "Gain on the shares moved", "=({F5}-{F6})*{F7}", "JPY", basis="Value (F5) less cost (F6)")
    s.row("C16", "Japan taxes the gain under its own law?", '=IF(AND({F3}>={L12},{F7}>={L13}),"yes","no")', "", "text")
    s.row("C17", "The treaty leaves Japan the right to tax?", '=IF(AND({F3}>={L15},{F7}>={L16}),"yes","no")', "", "text")
    s.row("C18", "Rate", "={L11}*(1+{L14})", "", "pct")
    s.row("C19", "Japanese tax on the transfer (one-off cost)", '=IF(AND({C16}="yes",{C17}="yes"),{C15}*{C18},0)', "JPY",
          basis="Singapore does not tax this capital gain of an individual")
    s.row("C20", "Payback in dividends of this size", "={C19}/{C14}", "dividends", "n4")
    s.row("C21", "Dividends in the last twelve months", "={F1}+{F2}", "JPY", basis="June 2026 and this dividend; a recent level, not a forecast")
    s.row("C22", "Saving per year at that level", "={C21}*({C3}-{C8})", "JPY")
    s.row("C23", "Payback in years", "={C19}/{C22}", "years", "n4")

    s.section("This dividend, and the case against the client")
    s.row("C24", "Reduced rate at this dividend if the shares are moved first?", '=IF(AND({F3}*{F7}>={L5},{F8}>={L6}),"yes","no")', "", "text",
          "Six months not yet held at the end of its accounting period")
    s.row("C25", "Tax on this dividend if the shares are moved first", '={F1}*MIN({C1},IF({C24}="yes",{L4},{L3}))', "JPY")
    s.row("C26", "Tax today if beneficial ownership is denied (no treaty)", "={F1}*{C1}", "JPY")

    src = PROG["jp_sg"]["source"]
    s.results([
        ("R1", "Tax on the dividend today", "C6", p["current_structure.tax"], "amt", 1),
        ("R2", "Tax on a dividend under Plan A (later dividends)", "C13", p["plan_a.tax"], "amt", 1),
        ("R3", "Saving per dividend", "C14", p["plan_a.saving"], "amt", 1),
        ("R4", "One-off cost of the restructuring", "C19", p["plan_a.one_off"], "amt", 1),
        ("R5", "Payback in dividends", "C20", p["plan_a.payback"], "n4", 0.0001),
        ("R6", "Payback in years", "C23", p["plan_a.years"], "n4", 0.0001),
        ("R7", "Tax on this dividend if the shares are moved first", "C25", p["plan_a.without_wait"], "amt", 1),
        ("R8", "Tax today if beneficial ownership is denied", "C26", p["current_structure.if.bo@jp"], "amt", 1),
    ], src)
    return s


def cn_reloc(wb):
    p = PROG["cn_reloc"]
    s = Sheet(wb, "CN relocation", "Case 2: a Mainland trading company moves its business abroad (optimization/examples/case_relocate_cn.json)",
              "A Shanghai trading company, wholly owned by a Mainland resident individual, pays out CNY 10 million a year after 25% enterprise income "
              "tax. Compared on the tax per 100 of pre-tax profit: staying, or moving the business to a new company in Singapore, Hong Kong or the "
              "UAE, the Mainland company being liquidated.")
    s.section("Facts (input of the example case)")
    s.row("F1", "Dividend per payment (profit after tax, all paid out)", 10000000, "CNY", basis="Input: amount", kind="fact")
    s.row("F2", "Enterprise income tax rate of the company", 0.25, "", "pct", "Input: payment.payer_tax_rate", kind="fact")
    s.row("F3", "Realisable value of all assets", 80000000, "CNY", basis="Input: relocation.assets_value", kind="fact")
    s.row("F4", "Tax basis of the assets", 60000000, "CNY", basis="Input: relocation.assets_tax_basis", kind="fact")
    s.row("F5", "Liquidation costs", 1000000, "CNY", basis="Input: relocation.liquidation_costs", kind="fact")
    s.row("F6", "Debts", 20000000, "CNY", basis="Input: relocation.liabilities", kind="fact")
    s.row("F7", "Accumulated undistributed profits and surplus reserves", 30000000, "CNY", basis="Input: relocation.retained_earnings", kind="fact")
    s.row("F8", "Shareholder's investment cost", 10000000, "CNY", basis="Input: valuation cn:company.cost_base", kind="fact")
    s.row("F9", "Shareholding", 1, "", "pct", "Input: payment.holding_pct", kind="fact")
    s.row("F10", "HKD per CNY", 1.1471, "HKD", "n4", "ECB reference rate of 30 April 2026 (Frankfurter), the fx table of the case", kind="fact")
    s.row("F11", "AED per CNY", 0.550635, "AED", "p100", "ECB reference rate of 30 April 2026 (Frankfurter), the fx table of the case", kind="fact")

    s.section("Law")
    s.row("L1", "Mainland enterprise income tax", 0.25, "", "pct", "Enterprise Income Tax Law art. 4", "企业所得税的税率为25％", "law")
    s.row("L2", "Moving the registration abroad is a deemed liquidation", "deemed liquidation", "", "text", "Caishui [2009] No. 59 item 4(1)",
          "或将登记注册地转移至中华人民共和国境外（包括港澳台地区），应视同企业进行清算、分配，股东重新投资成立新企业", "law")
    s.row("L3", "Liquidation income", "realisable value - tax basis - costs", "", "text", "Caishui [2009] No. 60 item 4",
          "企业的全部资产可变现价值或交易价格，减除资产的计税基础、清算费用、相关税费，加上债务清偿损益等后的余额，为清算所得", "law")
    s.row("L4", "Shareholder: the dividend part of the residual assets", "share of undistributed profits", "", "text", "Caishui [2009] No. 60 item 5",
          "被清算企业的股东分得的剩余资产的金额，其中相当于被清算企业累计未分配利润和累计盈余公积中按该股东所占股份比例计算的部分，应确认为股息所得", "law")
    s.row("L5", "Shareholder: the rest above the investment cost is a gain", "rest - investment cost", "", "text", "Caishui [2009] No. 60 item 5",
          "剩余资产减除股息所得后的余额，超过或低于股东投资成本的部分，应确认为股东的投资转让所得或损失", "law")
    s.row("L6", "Individual income tax on dividends and on property transfer income", 0.20, "", "pct", "Individual Income Tax Law art. 3",
          "利息、股息、红利所得，财产租赁所得，财产转让所得和偶然所得，适用比例税率，税率为百分之二十", "law")
    s.row("L7", "A resident individual is taxed on income from inside and outside China", "worldwide", "", "text", "Individual Income Tax Law art. 1",
          "居民个人从中国境内和境外取得的所得，依照本法规定缴纳个人所得税", "law")
    s.row("L8", "Singapore corporate tax", 0.17, "", "pct", "Income Tax Act 1947 s43(1)", "tax at the rate of 17% on every dollar of the chargeable income thereof", "law")
    s.row("L9", "Singapore tax on dividends paid by a Singapore company (one-tier, none withheld)", 0, "", "pct", "Income Tax Act 1947 s13(1)(za)",
          "any dividends paid on or after 1 January 2008 by any company resident in Singapore", "law")
    s.row("L10", "Hong Kong profits tax, first tier", 0.0825, "", "pct", "Inland Revenue Ordinance Sch. 8B",
          "at the rate of 8.25% on section 14 assessable profits up to $2,000,000", "law")
    s.row("L11", "Hong Kong first tier up to", 2000000, "HKD", basis="Inland Revenue Ordinance Sch. 8B", law="up to $2,000,000", kind="law")
    s.row("L12", "Hong Kong profits tax, second tier", 0.165, "", "pct", "Inland Revenue Ordinance Sch. 8B",
          "at the rate of 16.5% on any part of section 14 assessable profits over $2,000,000", "law")
    s.row("L13", "Hong Kong tax withheld on dividends", 0, "", "pct", "Library absence record hk.absent.company.outbound_wht",
          "No withholding tax on dividends paid to non-residents: s20B collects tax through the payer only for sums deemed by s15(1)(a), (b), (ba) "
          "or (bb) and for entertainers and sportsmen", "law")
    s.row("L14", "UAE corporate tax on Taxable Income up to AED 375,000", 0, "", "pct", "Cabinet Decision 116/2022 art. 2(1)",
          "the portion of Taxable Income of the Taxable Person not exceeding (375,000) three hundred seventy-five thousand dirhams shall be subject "
          "to Corporate Tax at the rate of (0%) zero percent", "law")
    s.row("L15", "UAE first band up to", 375000, "AED", basis="Cabinet Decision 116/2022 art. 2(1)", law="not exceeding (375,000) three hundred seventy-five thousand dirhams", kind="law")
    s.row("L16", "UAE corporate tax above AED 375,000", 0.09, "", "pct", "Cabinet Decision 116/2022 art. 3",
          "the Taxable Income of a Taxable Person that exceeds the amount of (375,000) three hundred seventy-five thousand dirhams shall be subject "
          "to Corporate Tax at (9%) nine percent in the relevant Tax Period.", "law")
    s.row("L17", "UAE withholding tax on income paid to a non-resident", 0, "", "pct", "Federal Decree-Law 47/2022 art. 45(1)",
          "The income earned in the State by a non-resident person shall be subject to tax at a rate of (0%) zero percent in form of withholding tax", "law")

    s.section("Cost of leaving the Mainland (deemed liquidation)")
    s.row("C1", "Liquidation income", "={F3}-{F4}-{F5}", "CNY", basis="L3")
    s.row("C2", "Enterprise income tax on it", "={C1}*{L1}", "CNY")
    s.row("C3", "Residual assets for the shareholder", "=({F3}-{F5}-{C2}-{F6})*{F9}", "CNY", basis="Value less costs, the liquidation tax and the debts")
    s.row("C4", "Dividend part", "=MIN({C3},{F9}*({F7}+{C1}-{C2}))", "CNY", "amt",
          "L4: accumulated profits read as including the liquidation income after its tax (the rule layer's decision D-cn-11 in rule/decision.csv reads it the same way)")
    s.row("C5", "Individual income tax on the dividend part", "={C4}*{L6}", "CNY")
    s.row("C6", "Gain part", "=MAX(0,{C3}-{C4}-{F8})", "CNY", basis="L5")
    s.row("C7", "Individual income tax on the gain part", "={C6}*{L6}", "CNY")
    s.row("C8", "Cost of leaving", "={C2}+{C5}+{C7}", "CNY")

    s.section("Tax per 100 of pre-tax profit")
    s.row("C9", "Profit before tax per payment", "={F1}/(1-{F2})", "CNY", "amt2")
    s.row("C10", "Staying: 25 in the company, then 20% of the rest on the dividend", "=100*{F2}+(100-100*{F2})*{L6}", "per 100", "p100")
    s.row("C11", "Singapore: corporate tax per 100", "=100*{L8}", "per 100", "p100")
    s.row("C12", "Singapore: total per 100", "={C11}+(100-{C11})*{L9}+(100-{C11})*(1-{L9})*{L6}", "per 100", "p100",
          "No Singapore tax on the dividend; 20% in the Mainland (L7, L6)")
    s.row("C13", "Hong Kong: profit in HKD", "={C9}*{F10}", "HKD", "amt2")
    s.row("C14", "Hong Kong: profits tax", "=MIN({C13},{L11})*{L10}+MAX({C13}-{L11},0)*{L12}", "HKD", "amt2")
    s.row("C15", "Hong Kong: profits tax per 100", "={C14}/{C13}*100", "per 100", "p100")
    s.row("C16", "Hong Kong: total per 100", "={C15}+(100-{C15})*{L13}+(100-{C15})*(1-{L13})*{L6}", "per 100", "p100")
    s.row("C17", "UAE: profit in AED", "={C9}*{F11}", "AED", "amt2")
    s.row("C18", "UAE: corporate tax", "=MIN({C17},{L15})*{L14}+MAX({C17}-{L15},0)*{L16}", "AED", "amt2")
    s.row("C19", "UAE: corporate tax per 100", "={C18}/{C17}*100", "per 100", "p100")
    s.row("C20", "UAE: total per 100", "={C19}+(100-{C19})*{L17}+(100-{C19})*(1-{L17})*{L6}", "per 100", "p100")
    s.row("C21", "Saving per payment, moving to the UAE", "=({C10}-{C20})/100*{C9}", "CNY", "amt2")
    s.row("C22", "Payback of the cost of leaving, in payments", "={C8}/{C21}", "payments", "n4")

    rows = p["rows"]
    src = p["source"]
    s.results([
        ("R1", "Cost of leaving the Mainland", "C8", p["leaving_total"], "amt", 1),
        ("R2", "Staying: tax per 100 of profit", "C10", rows["cn"], "p100", 0.00001),
        ("R3", "Singapore: tax per 100 of profit", "C12", rows["sg"], "p100", 0.00001),
        ("R4", "Hong Kong: tax per 100 of profit", "C16", rows["hk"], "p100", 0.00001),
        ("R5", "UAE: tax per 100 of profit", "C20", rows["ae"], "p100", 0.00001),
        ("R6", "Saving per payment, moving to the UAE", "C21", p["ae_saving"], "amt", 1),
        ("R7", "Payback in payments, moving to the UAE", "C22", p["ae_payback"], "n4", 0.0001),
    ], src)
    return s


def jp_exit(wb):
    p = PROG["jp_ae"]
    s = Sheet(wb, "JP exit UAE", "Case 3: a Japanese founder moves to the UAE (optimization/examples/case_exit_jp_ae.json)",
              "A Japanese resident of ten years holds shares worth JPY 1.5 billion (cost JPY 100 million) and moves to the UAE. Japan treats the "
              "shares as sold on departure.")
    s.section("Facts (input of the example case)")
    s.row("F1", "Value of the securities held at departure", 1500000000, "JPY", basis="Input: payee.facts.exit_assets_value", kind="fact")
    s.row("F2", "Their acquisition cost", 100000000, "JPY", basis="Input: payee.facts.exit_assets_cost", kind="fact")
    s.row("F3", "Years resident in Japan in the last ten years", 10, "years", "int", "Input: payee.facts.years_resident_last_10", kind="fact")
    s.section("Law")
    s.row("L1", "Securities on departure are treated as transferred", "deemed transfer", "", "text", "Income Tax Act art. 60-2(1)",
          "当該有価証券等の譲渡があつたものとみなす", "law")
    s.row("L2", "Not taxed if the securities are worth less than", 100000000, "JPY", basis="Income Tax Act art. 60-2(5)", law="一億円未満である居住者", kind="law")
    s.row("L3", "Not taxed if resident for no more than (in the last ten years)", 5, "years", "int", "Income Tax Act art. 60-2(5)",
          "期間として政令で定める期間の合計が五年以下である居住者", "law")
    s.row("L4", "Tax on the gain", 0.15, "", "pct", "Special Taxation Measures Act art. 37-10(1)", "百分の十五に相当する金額に相当する所得税を課する", "law")
    s.row("L5", "Reconstruction surtax on that income tax", 0.021, "", "pct", "Act on Special Measures for Reconstruction Funding art. 13",
          "基準所得税額に百分の二・一の税率を乗じて計算した金額とする", "law")
    s.section("Calculation")
    s.row("C1", "Exit tax applies?", '=IF(AND({F1}>={L2},{F3}>{L3}),"yes","no")', "", "text")
    s.row("C2", "Gain", "={F1}-{F2}", "JPY")
    s.row("C3", "Rate", "={L4}*(1+{L5})", "", "pct")
    s.row("C4", "Exit tax", '=IF({C1}="yes",{C2}*{C3},0)', "JPY")
    s.results([("R1", "Japanese exit tax", "C4", p["exit_tax"], "amt", 1)], p["source"])
    return s


def kr_exit(wb):
    p = PROG["kr_sg"]
    s = Sheet(wb, "KR exit SG", "Case 4: a Korean shareholder moves to Singapore (optimization/examples/case_exit_kr_sg.json)",
              "A Korean resident of ten years holds 10% of an unlisted Korean company, worth KRW 2.5 billion (cost KRW 2.0 billion), and moves to "
              "Singapore. Korea treats a major shareholder's shares as sold on departure and taxes the gain on a progressive scale.")
    s.section("Facts (input of the example case)")
    s.row("F1", "Market value of the shares at departure", 2500000000, "KRW", basis="Input: payee.facts.exit_assets_value", kind="fact")
    s.row("F2", "Their acquisition cost", 2000000000, "KRW", basis="Input: payee.facts.exit_assets_cost", kind="fact")
    s.row("F3", "Holding in the company (unlisted)", 0.10, "", "pct", "Input: payment.holding_pct, payer_listed false", kind="fact")
    s.row("F4", "Years with an address or residence in Korea in the ten years before departure", 10, "years", "int",
          "Input: payee.facts.years_resident_last_10", kind="fact")
    s.section("Law")
    s.row("L1", "Taxed if resident at least (in the ten years before departure)", 5, "years", "int", "Income Tax Act art. 118-9(1)(i)",
          "1. 출국일 10년 전부터 출국일까지의 기간 중 국내에 주소나 거소를 둔 기간의 합계가 5년 이상일 것", "law")
    s.row("L2", "Major shareholder of an unlisted company: holding at least", 0.04, "", "pct", "Enforcement Decree art. 167-8(1)(a)",
          "주식등의 양도일이 속하는 사업연도의 직전 사업연도 종료일 현재 주주 1인 및 주권비상장법인기타주주의 소유주식의 비율 합계가 100분의 4 이상인 경우", "law")
    s.row("L3", "... or shares worth at least", 1000000000, "KRW", basis="Enforcement Decree art. 167-8(1)(b)",
          law="주주 1인 및 주권비상장법인기타주주가 소유하고 있는 해당 법인의 주식등의 시가총액이 10억원 ... 이상인 경우", kind="law")
    s.row("L4", "Transfer value: market value on the day of departure", "market value", "", "text", "Income Tax Act art. 118-10(1)",
          "국외전출자 국내주식등의 양도가액은 출국일 당시의 시가로 한다.", "law")
    s.row("L5", "Basic deduction a year", 2500000, "KRW", basis="Income Tax Act art. 118-10(4)",
          law="양도소득과세표준은 제3항에 따른 양도소득금액에서 연 250만원을 공제한 금액으로 한다.", kind="law")
    s.row("L6", "Rate up to KRW 300 million", 0.20, "", "pct", "Income Tax Act art. 118-11", "3억원 이하 20퍼센트", "law")
    s.row("L7", "First band up to", 300000000, "KRW", basis="Income Tax Act art. 118-11", law="3억원 이하", kind="law")
    s.row("L8", "Rate above KRW 300 million", 0.25, "", "pct", "Income Tax Act art. 118-11", "3억원 초과 6천만원 + (3억원 초과액 × 25퍼센트)", "law")
    s.section("Calculation")
    s.row("C1", "Major shareholder?", '=IF(OR({F3}>={L2},{F1}>={L3}),"yes","no")', "", "text")
    s.row("C2", "Exit tax applies?", '=IF(AND({F4}>={L1},{C1}="yes"),"yes","no")', "", "text")
    s.row("C3", "Gain", "={F1}-{F2}", "KRW")
    s.row("C4", "Taxable amount after the basic deduction", "=MAX({C3}-{L5},0)", "KRW")
    s.row("C5", "Exit tax", '=IF({C2}="yes",MIN({C4},{L7})*{L6}+MAX({C4}-{L7},0)*{L8},0)', "KRW")
    s.results([("R1", "Korean exit tax", "C5", p["exit_tax"], "amt", 1)], p["source"])
    return s


def overview(wb, sheets):
    ws = wb.active
    ws.title = "Overview"
    for col, w in {"A": 26, "B": 50, "C": 18, "D": 18, "E": 16, "F": 12}.items():
        ws.column_dimensions[col].width = w
    lines = [
        ("Hand calculation benchmark: four cases recomputed from the law", font(bold=True, size=14)),
        ("What this is", font(bold=True)),
        ("Each case sheet recomputes the program's figures with Excel formulas written from the text of the law. Client facts and legal values "
         "are input cells (blue) with their source and, for the law, the verbatim text; every step is a formula (black), so changing a fact or a "
         "rate recomputes the sheet. The results table of each sheet sets the hand figure against the program's figure.", font()),
        ("Who prepared it", font(bold=True)),
        ("Prepared by the project's AI developer. It recomputes every figure independently of the program's rule engine, but reads the law "
         "through the same library (database/) and the same interpretive decisions noted in the Basis column: a check by the same team, not an "
         "independent review.", font()),
        ("Program figures", font(bold=True)),
        (PROG["note"], font()),
        ("Tolerance", font(bold=True)),
        ("A figure matches when the difference is at most 1 unit of currency for amounts, 0.0001 for counts of payments or years and "
         "0.00001 for tax per 100 of profit: the program rounds to six decimals at each step.", font()),
        ("Colours", font(bold=True)),
        ("Blue: input (client fact, legal value, program figure). Black: formula. Green: link to another sheet.", font()),
    ]
    r = 1
    for text, f in lines:
        c = ws.cell(row=r, column=1, value=text)
        c.font = f
        c.alignment = Alignment(wrap_text=True, vertical="top")
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
        if len(text) > 120:
            ws.row_dimensions[r].height = 13 * math.ceil(len(text) / 120)
        r += 1
    r += 1
    for i, h in enumerate(("Case", "Figure", "Hand calculation", "Program", "Difference", "Check"), 1):
        c = ws.cell(row=r, column=i, value=h)
        c.font, c.fill = font(bold=True), HEAD_FILL
    r += 1
    first = r
    for s in sheets:
        for figure, row in s.results_rows:
            ref = "'%s'!" % s.name
            vals = [s.name, figure, "=%sC%d" % (ref, row), "=%sD%d" % (ref, row), "=%sE%d" % (ref, row), "=%sG%d" % (ref, row)]
            fmt = s.ws.cell(row=row, column=3).number_format
            for i, v in enumerate(vals, 1):
                c = ws.cell(row=r, column=i, value=v)
                c.font = font(color=GREEN if i > 2 else BLACK, bold=(i == 6))
                if i in (3, 4, 5):
                    c.number_format = fmt if i < 5 else s.ws.cell(row=row, column=5).number_format
            r += 1
    r += 1
    c = ws.cell(row=r, column=1, value="Figures that match")
    c.font = font(bold=True)
    c = ws.cell(row=r, column=2, value='=COUNTIF(F%d:F%d,"match")&" of "&COUNTA(F%d:F%d)' % (first, r - 2, first, r - 2))
    c.font = font(bold=True)
    ws.freeze_panes = "A2"


def print_setup(ws):
    ws.page_setup.orientation = "landscape"
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True


def main():
    wb = Workbook()
    sheets = [jp_sg(wb), cn_reloc(wb), jp_exit(wb), kr_exit(wb)]
    overview(wb, sheets)
    for ws in wb.worksheets:
        print_setup(ws)
    wb.save(OUT)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
