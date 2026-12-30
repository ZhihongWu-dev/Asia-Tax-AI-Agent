"""Relocating the paying company (optimization layer spec §4.11, 2026-12-19).

The payer's business moves to a new company in another jurisdiction: in the jurisdiction left the company is taxed as
liquidated (exit cell <jur>|company|exit|*) and its shareholder receives the residual assets, part as a dividend and
part as a gain on the investment; from then on the profits are earned and taxed by the new company and paid on from
there. The optimizer is run once more for each jurisdiction the company could move to, with the new company as payer.
Structures are compared on tax per 100 of pre-tax profit (corporate tax of the paying company plus the tax on the way to
the destination), because a move changes where the profit is taxed. Only run when the input carries `relocation`.

Extensible by data, not code: the corporate tax of a company anywhere is read from the charge rules of the rule layer's
cell <jur>|company|final|* (base rate, brackets, reduced rates under conditions), so a regime added there (an SME rate, a
partial exemption, an incentive with its conditions) enters the comparison with no change here; an open condition is a
point (the floor takes the reduced rate, the ceiling not). Where the group already has a company in the jurisdiction,
the business moves into that company (kind "merge"); elsewhere into a new company (kind "relocate"). Whether a company
managed from the jurisdiction left stays resident there is read from that jurisdiction's residence cell.
"""
import copy
from pathlib import Path

SIDES = ("floor", "ceiling")
FIGURES = ("assets_value", "assets_tax_basis", "liabilities", "liquidation_costs", "retained_earnings")
CONDUCT = ("this_payment_can_wait", "declared_to_payee", "this_payment_to_payee", "declared_on", "receive_at_destination")
CHARGE = ("rate", "schedule", "surtax")          # the rules of a final cell that charge the company's profit, not its dividend reliefs


def num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def r6(x):
    return None if x is None else round(float(x) + 0.0, 6)


def on_profit(cit, per_100):
    """Tax per 100 of pre-tax profit: corporate tax at `cit` %, then the tax on the dividend paid out of what is left."""
    if cit is None or not per_100 or per_100.get("floor") is None:
        return None
    return {s: r6(cit + (100 - cit) * per_100[s] / 100) for s in SIDES}


def company_tax(opt, jur, profit=None, facts=None):
    """Corporate tax of a company of `jur` on a business profit of `profit` (payment currency), from the charge rules of the
    cell <jur>|company|final|* without the dividend reliefs of that cell. -> {floor, ceiling (effective %), needs, rules,
    cite_ids} or None when the cell has no charge rule. Without a profit, brackets give their lowest and highest rate."""
    from optimize import ev, strip_items
    if not any(r["eff"] in CHARGE for r in opt.rs.candidates(jur, "company", "final", "*", opt.date)):
        return None
    f = {"incorporated_in": jur, "managed_in": jur, "payee_resident": True, "listed": False}
    f.update(facts or {})
    fx_missing = False
    if profit is not None:
        local = opt.convert(float(profit), opt.currency, opt.jur_ccy(jur))
        if local is not None:
            f.update(amount_payee_ccy=local, other_taxable_income=0)
        fx_missing = local is None                                # brackets then span their lowest to highest rate
    item = strip_items([ev.eval_cell(opt.rs, "%s|company|final|*" % jur, opt.date, f, opt.answers, "plan",
                                     suppress=lambda side, r: r["eff"] not in CHARGE)])[0]
    return {"slot_key": item["slot_key"], "floor": item["floor"]["value"], "ceiling": item["ceiling"]["value"], "needs": item["needs"],
            "rules": item["rules_applied"], "cite_ids": item["cite_ids"], "profit_local": f.get("amount_payee_ccy"), "fx_missing": fx_missing}


def gross_up(opt, jur, amount, facts=None):
    """The pre-tax profit behind a dividend of `amount` (payment currency) paid out of all the after-tax profit of a company
    of `jur`, on the floor of its corporate tax. Brackets make the rate depend on the profit, so iterate. -> (profit, tax)."""
    profit = None
    for _ in range(60):
        ct = company_tax(opt, jur, profit, facts)
        if not ct or ct["floor"] is None or ct["floor"] >= 100:
            return None, ct
        nxt = amount * 100 / (100 - ct["floor"])
        if profit is not None and abs(nxt - profit) <= 1e-9 * max(1.0, abs(nxt)):
            break
        profit = nxt
    return nxt, company_tax(opt, jur, nxt, facts)


def stays_resident(opt, home, jur, facts):
    """Would a company incorporated in `jur` but managed from `home` stay resident of `home`? From the residence cell of
    `home`. -> {resident, rules, cite_ids} or None."""
    from optimize import ev, strip_items
    if jur == home or not opt.rs.candidates(home, "company", "residence", "*", opt.date):
        return None
    f = dict(facts or {}, incorporated_in=jur, managed_in=home)
    item = strip_items([ev.eval_cell(opt.rs, "%s|company|residence|*" % home, opt.date, f, opt.answers, "plan")])[0]
    return {"resident": item["ceiling"]["value"], "rules": item["rules_applied"]["ceiling"], "cite_ids": item["cite_ids"]}


def best_of(brief):
    """(structure, all_favourable per_100, all_unfavourable per_100) of the first ranked structure of a brief."""
    s = next((x for x in brief.get("structures") or [] if x.get("structure_rank") == 1), None)
    if not s:
        return None, None, None
    fav = (s.get("all_favourable") or {}).get("per_100")
    unf = (s.get("all_unfavourable") or {}).get("per_100") or fav
    return s, fav, unf


def as_is_range(taxes):
    """Floor and ceiling of the as-is hop over its branches: the tax on a dividend paid to the present holder."""
    rows = [t["per_100"] for t in taxes if t["cand_id"] == "c0" and t.get("per_100")]
    if not rows or any(r.get("floor") is None or r.get("ceiling") is None for r in rows):
        return None
    return {"floor": min(r["floor"] for r in rows), "ceiling": max(r["ceiling"] for r in rows)}


def base_input(opt):
    inp = copy.deepcopy(opt.inp)
    for k in ("relocation", "past_payments"):
        inp.pop(k, None)
    inp["valuation"] = {k: v for k, v in (inp.get("valuation") or {}).items() if k != opt.source}
    inp["constraints"] = {k: v for k, v in (inp.get("constraints") or {}).items() if k not in CONDUCT}
    inp["mode"] = "plan"                                          # a company destination there is reached by the new payer itself
    return inp


def sub_input(opt, jur, head, amount):
    """The input of the run with a new company in `jur` as payer: same holder, stake and destinations, a company
    incorporated and managed there, paying the profit left after its corporate tax (`head`: its headline rate)."""
    inp = base_input(opt)
    inp["payer"] = {"jur": jur, "facts": {"incorporated_in": jur, "managed_in": jur, "listed": False}}
    pay = {k: v for k, v in opt.payment.items() if not k.startswith("payer_") and not k.startswith("accounting_") and k != "holding_months_at_period_end"}
    pay.update(holding_months=0, payer_listed=False, payer_tax_rate=head, payer_income_taxed=True, payer_jur=jur)
    inp["payment"] = pay
    inp["amount"] = amount
    return inp


def facts_of(opt, node):
    if node == opt.payee_node:
        return dict(opt.payee.get("facts") or {})
    return dict((opt.entities.get(node) or {}).get("facts") or {})


def holder_of(opt, node):
    return next(((k, e) for k, e in opt.entities.items() if e.get("holds") == node), (None, None))


def merge_input(opt, node, head, amount):
    """The input of the run with the business moved into the group's company `node`: it pays, the one that holds it receives
    (its stake and holding period as stated), the rest of the group stays as it is. None when no holder is stated."""
    from optimize import split_node
    H, he = holder_of(opt, node)
    if not H:
        return None
    jur, _ = split_node(node)
    hj, hs = split_node(H)
    yf = facts_of(opt, node)
    inp = base_input(opt)
    inp["payer"] = {"jur": jur, "facts": {"incorporated_in": yf.get("incorporated_in", jur), "managed_in": yf.get("managed_in", jur),
                                          "listed": bool(yf.get("listed"))}}
    inp["payee"] = {"jur": hj, "subject": hs, "facts": dict(he.get("facts") or {})}
    pay = {k: v for k, v in opt.payment.items() if not k.startswith("payer_") and not k.startswith("accounting_")
           and k not in ("holding_pct", "holding_months", "holding_months_at_period_end")}
    pay.update(holding_pct=he.get("holding_pct"), holding_months=he.get("holding_months") or 0, payer_listed=bool(yf.get("listed")),
               payer_tax_rate=head, payer_income_taxed=True, payer_jur=jur)
    inp["payment"] = pay
    inp["entities"] = {k: {kk: vv for kk, vv in e.items() if vv is not None} for k, e in opt.entities.items() if k not in (node, H)}
    inp["destinations"] = [d for d in opt.destinations if d != node]
    inp["amount"] = amount
    return inp


def liquidation(opt, spec, taxes):
    """One-off cost of leaving (payment currency): the company's tax on its liquidation income, the shareholder's tax on
    the dividend part and on the gain part of the residual assets (D-cn-11)."""
    S = opt.payer["jur"]
    ccy = spec.get("currency") or opt.jur_ccy(S)
    out = {"currency": ccy, "flags": [], "parts": {}}
    missing = [k for k in FIGURES if not num(spec.get(k))]
    val = (opt.valuation or {}).get(opt.source) or {}
    cost = val.get("cost_base")
    if not num(cost):
        missing.append("valuation.%s.cost_base" % opt.source)
    if missing:
        out.update(missing=missing, total=None)
        out["flags"].append("relocation_inputs_missing")
        return out
    if val.get("cost_currency") and val["cost_currency"] != ccy:
        cost = opt.convert(float(cost), val["cost_currency"], ccy)
        if cost is None:
            out.update(total=None); out["flags"].append("fx_missing"); return out
    from optimize import ev, strip_items
    item = strip_items([ev.eval_cell(opt.rs, "%s|company|exit|*" % S, opt.date, {}, opt.answers, "plan")])[0]
    rate = {s: (item[s]["value"] or 0.0) for s in SIDES}
    a, basis, debts, costs, kept = (float(spec[k]) for k in FIGURES)
    income = a - basis - costs                                    # Caishui [2009] No. 60 item 4
    pct = float(opt.payment.get("holding_pct") or 0) / 100
    div_rate = as_is_range(taxes)
    parts = {}
    for s in SIDES:
        eit = max(income, 0.0) * rate[s] / 100
        residual = a - costs - eit - debts                        # item 5: what can be distributed
        share = pct * residual
        dividend = min(max(share, 0.0), max(pct * (kept + income - eit), 0.0))
        gain = share - dividend - float(cost)
        parts[s] = {"liquidation_income": r6(income), "company_tax": r6(eit), "residual": r6(residual), "to_holder": r6(share),
                    "dividend": r6(dividend), "gain": r6(gain)}
    out["parts"] = parts
    out["exit_item"] = {"slot_key": item["slot_key"], "rate": rate, "rules": item["rules_applied"]}
    if div_rate is None:
        out.update(total=None); out["flags"].append("dividend_rate_missing"); return out
    gain_tax = {}
    for s in SIDES:
        g = parts[s]["gain"]
        if g <= 0:
            gain_tax[s] = 0.0
            continue
        saved = opt.valuation
        opt.valuation = dict(saved, **{opt.source: {"appraised_value": (parts[s]["to_holder"] - parts[s]["dividend"]) / pct,
                                                    "cost_base": float(cost), "currency": ccy}})
        try:
            rec = opt._transfer(opt.source, opt.payee_node, None, opt.payment.get("holding_pct"), "transfer")
            oo = opt.one_off({"cand_id": "relocation", "as_is": True}, [rec])
        finally:
            opt.valuation = saved
        row = (oo.get("transfers") or [{}])[0]
        gain_tax[s] = (row.get("income_tax") or {}).get(s)
        if gain_tax[s] is None:
            out["flags"] += oo.get("flags") or []
    fx = opt.convert(1.0, ccy, opt.currency)
    if fx is None or any(gain_tax[s] is None for s in SIDES):
        out.update(total=None); out["flags"].append("fx_missing" if fx is None else "gain_tax_missing"); return out
    total = {}
    for s in SIDES:
        p = parts[s]
        p["dividend_tax"] = r6(p["dividend"] * div_rate[s] / 100)
        p["gain_tax"] = r6(gain_tax[s])
        p["company_tax_holder_share"] = r6(pct * p["company_tax"])   # the holder bears its share of the company's tax
        total[s] = r6((p["company_tax_holder_share"] + p["dividend_tax"] + p["gain_tax"]) * fx)
    out["dividend_rate"] = div_rate
    out["total"] = total
    return out


def study(opt, out_dir):
    spec = opt.inp.get("relocation")
    if not spec:
        return None
    out = Path(out_dir)
    S = opt.payer["jur"]
    res = {"from": S, "basis": "tax per 100 of pre-tax profit", "rows": [], "skipped": [], "notes": [], "flags": []}
    if not opt.constraints.get("allow_restructure", True):
        res["notes"].append("the client does not allow a restructuring: no relocation studied")
        return res
    if not any(r["jur"] == S and r["subject"] == "company" and r["slot"] == "exit" for r in opt.rs.rules):
        res["notes"].append("the library has no rules for a company leaving %s: relocation not studied" % S)
        res["flags"].append("company_exit_not_covered")
        return res
    own = opt.payment.get("payer_tax_rate")
    pfacts = dict((opt.payer.get("facts") or {}), **(spec.get("payer_facts") or {}))
    if num(own):                                                  # the client's own figure for the payer's corporate tax
        profit = opt.amount * 100 / (100 - float(own))
        cit_S = {"floor": float(own), "ceiling": float(own), "source": "payment.payer_tax_rate"}
    else:
        profit, ct = gross_up(opt, S, opt.amount, pfacts)
        if profit is None:
            res["notes"].append("no corporate tax of the payer (payment.payer_tax_rate or the rules of %s|company|final|*)" % S)
            return res
        cit_S = {"floor": ct["floor"], "ceiling": ct["ceiling"], "source": ct["slot_key"], "rules": ct["rules"], "needs": ct["needs"]}
    from optimize import Optimizer, jload
    brief = jload(out / "brief.json")
    taxes = jload(out / "tax.json")["taxes"]
    s0, fav0, unf0 = best_of(brief)
    as_is = next((t["per_100"] for t in taxes if t["branch_id"] == (brief.get("as_is") or {}).get("branch_id")), None)
    res.update(currency=opt.currency, profit_per_payment=r6(profit), payer_tax=cit_S, payer_tax_rate=cit_S["floor"],
               payer_tax_rate_source=cit_S["source"])
    stay = {"to": S, "kind": "stay", "cit": cit_S, "label": s0 and s0.get("label"), "path": s0 and s0.get("path"),
            "per_100_dividend": {"favourable": fav0, "unfavourable": unf0},
            "per_100_profit": {"favourable": on_profit(cit_S["floor"], fav0), "unfavourable": on_profit(cit_S["ceiling"], unf0)},
            "one_off": s0 and s0.get("one_off_total"), "products": "."}
    if as_is:
        res["today"] = {"per_100_dividend": as_is, "per_100_profit": on_profit(cit_S["floor"], as_is)}
    res["rows"].append(stay)
    liq = liquidation(opt, spec, taxes)
    res["leaving"] = liq
    res["flags"] += liq["flags"]
    best_stay = (stay["per_100_profit"]["favourable"] or {}).get("floor")
    wanted = [str(j).lower() for j in (spec.get("to") or [])]
    juris = sorted({n["jur"] for n in opt.graph["nodes"] if n["subject"] == "company"} - {S})
    for X in juris:
        if wanted and X not in wanted:
            continue
        node = "%s:company" % X
        merge = node == opt.payee_node or node in opt.entities
        facts = dict(facts_of(opt, node) if merge else {}, **(spec.get("company_facts") or {}))
        ct = company_tax(opt, X, profit, facts)
        if not ct or ct["floor"] is None:
            res["skipped"].append({"to": X, "why": "no corporate tax rules for a company there (%s|company|final|*)" % X}); continue
        if best_stay is not None and ct["floor"] >= best_stay:
            res["skipped"].append({"to": X, "why": "its corporate tax alone (%s%%) is not below the best structure without moving (%s per 100 of profit)"
                                   % (r6(ct["floor"]), best_stay)})
            continue
        if ct["fx_missing"] and "fx_missing" not in res["flags"]:
            res["flags"].append("fx_missing")
            res["notes"].append("no exchange rate from %s to some local currencies: bracketed corporate tax there spans its lowest to highest rate" % opt.currency)
        head = company_tax(opt, X, None, facts)["ceiling"]
        amount = profit * (100 - ct["floor"]) / 100                # the payer pays out all its profit after tax
        if merge and node in opt.destinations:                   # the profit is earned where the money is meant to end
            s, fav, unf, oo, where = {"label": None, "path": [node], "restructure": []}, {"floor": 0.0, "ceiling": 0.0}, {"floor": 0.0, "ceiling": 0.0}, None, None
        else:
            sub_in = merge_input(opt, node, head, amount) if merge else sub_input(opt, X, head, amount)
            if sub_in is None:
                res["skipped"].append({"to": X, "why": "the group's company there (%s) is not stated to be held by anyone, so the way on from it is unknown" % node})
                continue
            where = "relocation/%s" % X
            sub = Optimizer(sub_in)                             # one more run with the company there as payer
            sub.slim = True                                     # only its summary products are kept
            sub.run(out / "relocation" / X)
            s, fav, unf = best_of(jload(out / "relocation" / X / "brief.json"))
            if not s:
                res["skipped"].append({"to": X, "why": "no ranked structure from a company there"}); continue
            oo = s.get("one_off_total")
        one = None
        if liq.get("total") and oo and oo.get("floor") is not None:
            one = {k: r6(liq["total"][k] + oo[k]) for k in SIDES}
        elif liq.get("total") and not s.get("restructure"):
            one = dict(liq["total"])
        p_unf = on_profit(ct["ceiling"], unf)
        points, conditions = [], []
        if ct["needs"]:
            points.append({"key": "corporate_tax", "needs": ct["needs"], "rules": ct["rules"],
                           "why": "the rate of the company's own tax in %s depends on these facts; the floor takes the rate in the group's favour" % X.upper()})
        home = stays_resident(opt, S, X, facts)
        if merge:
            conditions.append("the business is carried on by the group's company in %s (%s), with its management and staff working there" % (X.upper(), node))
        else:
            conditions.append("the new company in %s is incorporated there and its management and staff work there" % X.upper())
        if home and home["resident"] is not False:
            conditions.append("managed from %s it would stay resident of %s (%s) and bear at least what staying costs" % (S.upper(), S.upper(), ", ".join(home["rules"])))
            points.append({"key": "managed_in", "rules": home["rules"], "cite_ids": home["cite_ids"],
                           "why": "if the company is managed from %s, it is resident there" % S.upper()})
            ref_unf = stay["per_100_profit"]["unfavourable"]
            if p_unf and ref_unf:
                p_unf = {k: max(p_unf[k], ref_unf[k]) for k in SIDES}
        res["rows"].append({"to": X, "kind": "merge" if merge else "relocate", "into": node if merge else None, "kept": where is None,
                            "cit": {"floor": ct["floor"], "ceiling": ct["ceiling"], "slot_key": ct["slot_key"], "rules": ct["rules"], "cite_ids": ct["cite_ids"]},
                            "label": s.get("label"), "path": s.get("path"),
                            "restructure_after": s.get("restructure"), "per_100_dividend": {"favourable": fav, "unfavourable": unf},
                            "per_100_profit": {"favourable": on_profit(ct["floor"], fav), "unfavourable": p_unf},
                            "one_off": one, "one_off_after_move": oo, "products": where, "points": points, "conditions": conditions})
    ref = stay["per_100_profit"]["favourable"]
    for r in res["rows"]:
        p = r["per_100_profit"]["favourable"]
        if r["kind"] == "stay" or not p or not ref:
            continue
        r["saving_per_payment_vs_stay"] = {s: r6(profit * (ref[s] - p[s]) / 100) for s in SIDES}
        if as_is:
            t = res["today"]["per_100_profit"]
            r["saving_per_payment_vs_today"] = {s: r6(profit * (t[s] - p[s]) / 100) for s in SIDES}
        sv = r["saving_per_payment_vs_stay"]["floor"]
        if r.get("one_off") and sv and sv > 0:
            r["payback_payments_vs_stay"] = r6(r["one_off"]["ceiling"] / sv)
    res["rows"].sort(key=lambda r: ((r["per_100_profit"]["favourable"] or {}).get("floor", 1e9), r["kind"] != "stay"))
    for i, r in enumerate(res["rows"], 1):
        r["rank"] = i
    top = res["rows"][0] if res["rows"] else None
    res["best"] = top and {"to": top["to"], "kind": top["kind"]}
    return res
