# STATUS

Written by `tools/build.py` at every build; do not edit. The acceptance of one jurisdiction is `python database/tools/build.py --jur <code>` (database_spec.en.md §5).

| What | Count |
|---|---|
| Documents | 669 |
| Clauses | 63392 |
| Clauses left out (superseded.csv) | 312 |
| Repealed-provision stubs left out | 50 |
| Parameters | 1077 |
| Treaty rows | 141 |
| Treaty list entries | 333 |
| Absence records | 111 |
| Errors / warnings | 21 / 234 |
| Gaps: (jurisdiction, category) / (jurisdiction, subject, slot) / treaty lists / pairs / unresolved downloads | 38 / 105 / 17 / 159 / 15 |

## Documents

| id | jur | type | category | format | text | slicing | clauses | title |
|---|---|---|---|---|---|---|---|---|
| ae.cabinet116.2022.taxable-threshold.en | ae | regulation | 1;2 | pdf | ok | ae_article | 8 | Cabinet Decision 116 of 2022 on the Taxable Income Threshold |
| ae.cabinet142.2024.dmtt.en | ae | regulation | 1;3 | pdf | ocr | page | 74 | Cabinet Decision 142 of 2024: Top-up Tax on Multinational En |
| ae.cabinet49.2023.natural-persons.en | ae | regulation | 2 | pdf | ok | ae_article | 9 | Cabinet Decision 49 of 2023 on Businesses or Business Activi |
| ae.fta.corporate-tax-faq | ae | guidance | 1;3;4;5;6;9 | html | ok | whole | 1 | Federal Tax Authority Corporate Tax FAQ |
| ae.fta.corporate-tax-registration | ae | page | page_deadlines | html | ok | whole | 1 | Corporate Tax Registration |
| ae.fta.foreign-source-income | ae | guidance | 4;5;6 | pdf | ok | numbered_para | 10 | Corporate Tax Guide: Taxation of Foreign Source Income |
| ae.fta.general-corporate-tax | ae | guidance | 1;2;3;4;5;6;7;9;page_rates | pdf | ok | numbered_para | 12 | Corporate Tax – General |
| ae.fta.natural-persons-2023 | ae | guidance | 2;page_rates | pdf | ok | page | 45 | Corporate Tax Guide: Taxation of Natural Persons |
| ae.fta.tax-resident-certificate-2024 | ae | guidance | 6;8 | pdf | ok | page | 67 | Tax Resident and Tax Residency Certificate |
| ae.fta.withholding-faq | ae | guidance | 7 | html | ok | whole | 1 | Federal Tax Authority FAQ: UAE Corporate Tax withholding tax |
| ae.law.corporate-tax.fta2022.en | ae | law | 1;4;9 | pdf | ok | ae_article | 330 | Taxation of Corporations and Businesses |
| ae.law.corporate-tax.legislation1582.en | ae | law | 1;4;9 | pdf | ok | ae_article | 323 | Federal Decree-Law No. (47) of 2022 On Corporate and Busines |
| ae.law.corporate-tax.mof2022.en | ae | law | 1;4;9 | pdf | ok | ae_article | 332 | Federal Decree-Law No. 47 of 2022 on the Taxation of Corpora |
| ae.mof.dta-index | ae | page | page_treaties | pdf | ok | page | 6 | Avoidance of Double Taxation Agreements |
| ae.mof.top-up-tax | ae | page | 3 | html | ok | whole | 1 | Top-up Tax |
| bd.bida.faq.20261106.en | bd | guidance | 7 | html | ok | html_section | 33 | Invest Bangladesh FAQ |
| bd.finance-act.2026.bn | bd | law | 1;2 | pdf | ok | page | 151 | অর্থ আইন, ২০২৬ |
| bd.ita2023.authentic.en | bd | law | 1;2;4;7;9;10 | pdf | ok | page | 287 | The Income Tax Act, 2023 (Authentic English Text) |
| bd.minlaw.finance-act.2026.bn | bd | law | 1;2 | html | ok | html_section | 23 | অর্থ আইন, ২০২৬ |
| bd.minlaw.finance-fy2025-26.2026.bn | bd | law | 1;2 | html | ok | html_section | 18 | অর্থ (২০২৫-২০২৬ অর্থ বৎসর) আইন, ২০২৬ |
| bd.minlaw.ita2023.bn | bd | law | 1;2;7 | html | ok | html_section | 19 | আয়কর আইন, ২০২৩ |
| bd.nbr.circular.2026-27.bn | bd | guidance | 11 | pdf | ok | numbered_para | 15 | আয়কর পরিপত্র ২০২৬-২০২৭ |
| bd.nbr.income-tax-glance.historical.en | bd | guidance | 11 | pdf | ok | numbered_para | 33 | Income Tax at a Glance |
| bd.nbr.treaty-list | bd | page | page_treaties | html | ok | html_section | 3 | Double Taxation Avoidance Agreement |
| bd.nbr.withholding-rules.2026.bn | bd | regulation | 1;2 | pdf | ok | page | 68 | উৎসে কর বিধিমালা, ২০২৬ |
| bh.law.income-tax.1979.ar | bh | law | 1;10 | html | ok | whole | 1 | مرسوم بقانون رقم (22) لسنة 1979 بشأن ضريبة الدخل |
| bh.law.mne-tax.2024.en | bh | law | 1 | docx | ok | whole | 1 | Legislative Decree No. (11) of 2024 regarding the Implementa |
| bh.nbr.map-guidance.2021.en | bh | guidance | page_treaties | pdf | ok | numbered_para | 19 | Guidance on Mutual Agreement Procedure (MAP), Version 1.1 |
| bh.nbr.treaty-network | bh | page | page_treaties | html | ok | html_section | 204 | Bahrain Tax Treaties Network |
| bt.assembly.sg-dtaa.first-second-reading.20260518.en | bt | guidance | 11 | html | ok | whole | 1 | First and Second Readings of Bills and Conventions |
| bt.drc.income-tax-notification.202512.en | bt | guidance | page_rates | pdf | ok | page | 4 | Notification on tax rates, filing obligations and presumptiv |
| bt.drc.income-tax-rules.2001.fifth-edition.en | bt | regulation | 11 | pdf | ok | page | 196 | Rules on the Income Tax Act of the Kingdom of Bhutan 2001 Fi |
| bt.drc.income-tax-rules.2025.en | bt | regulation | 1;2;10 | pdf | ok | page | 126 | Rules on the Income Tax Act of Bhutan 2025 |
| bt.drc.tds-return-deposit.202602.en | bt | guidance | page_deadlines | pdf | ok | page | 2 | Notification on withholding tax return filing obligations an |
| bt.gmc.income-tax-act.2025.en | bt | law | 1;2;4;9;10 | pdf | ok | page | 568 | Income Tax Act 2025 (Law No. 6 of 2025) |
| bt.gmc.income-tax-commencement.2026.en | bt | regulation | 1;2;4 | pdf | ok | page | 1 | Income Tax Act 2025 (Commencement) Notification 2026 |
| bt.iras.sg-treaty-entry.20261218.en | bt | guidance | 11 | html | ok | whole | 1 | Avoidance of Double Taxation Agreement between Singapore and |
| bt.mof.income-tax-rules.2025.marcopy.en | bt | regulation | 1;2;10 | pdf | ok | page | 127 | Rules on the Income Tax Act of Bhutan 2025 |
| bt.mof.revenue-report.2017-18.en | bt | guidance | 11 | pdf | ok | numbered_para | 15 | National Revenue Report 2017-2018 |
| bt.oecd.mli.signatories.20261112.en | bt | guidance | 11 | pdf | ok | alias of il.oecd.mli.signatories.20261112.en | 0 | OECD BEPS MLI signatories and parties status 12 November 202 |
| bt.parliament.income-tax-act.2025.en | bt | law | 1;2;4;9;10 | pdf | ok | page | 541 | Income Tax Act of Bhutan 2025 |
| cn.cs.2009-125 | cn | guidance | 1 | html | ok | cn_item | 16 | 财政部 国家税务总局关于企业境外所得税收抵免有关问题的通知 |
| cn.cs.2009-59 | cn | guidance | 9 | html | ok | cn_item | 13 | 财政部 国家税务总局关于企业重组业务企业所得税处理若干问题的通知 |
| cn.cs.2009-60 | cn | guidance | 9 | html | ok | cn_item | 6 | 财政部 国家税务总局关于企业清算业务企业所得税处理若干问题的通知 |
| cn.cs.2017-84 | cn | guidance | 1 | html | ok | cn_item | 4 | 财政部 税务总局关于完善企业境外所得税收抵免政策问题的通知 |
| cn.cs.2019-34 | cn | guidance | 6 | html | ok | cn_item | 3 | 财政部 税务总局关于在中国境内无住所的个人居住时间判定标准的公告 |
| cn.cs.2020-03 | cn | guidance | 2 | html | ok | cn_item | 14 | 财政部 税务总局关于境外所得有关个人所得税政策的公告 |
| cn.cs.2026-27 | cn | guidance | 2 | html | ok | cn_item | 3 | 关于外籍个人股息红利个人所得税政策有关事项的公告（财政部 税务总局公告2026年第27号） |
| cn.gsf.2009-02 | cn | guidance | 3;4 | html | ok | cn_article | 118 | 国家税务总局关于印发《特别纳税调整实施办法（试行）》的通知 |
| cn.gsf.2009-82 | cn | guidance | 6 | html | ok | cn_item | 9 | 国家税务总局关于境外注册中资控股企业依据实际管理机构标准认定为居民企业有关问题的通知 |
| cn.gsh.2009-37 | cn | guidance | 3 | html | ok | whole | 1 | 国家税务总局关于简化判定中国居民股东控制外国企业所在国实际税负的通知 |
| cn.law.eit | cn | law | 1;3;4;9 | html | ok | cn_article | 60 | 中华人民共和国企业所得税法 |
| cn.law.iit | cn | law | 2;3;4 | html | ok | cn_article | 22 | 中华人民共和国个人所得税法 |
| cn.law.stamp | cn | law | 9 | html | ok | cn_article | 20 | 中华人民共和国印花税法 |
| cn.law.stamp.a01 | cn | attachment | 9 | pdf | ok | page | 7 | 中华人民共和国印花税法（含印花税税目税率表） |
| cn.law.tca | cn | law | 10 | html | ok | cn_article | 94 | 中华人民共和国税收征收管理法 |
| cn.order.32 | cn | regulation | 4 | html | ok | cn_article | 22 | 一般反避税管理办法（试行） |
| cn.reg.eit | cn | regulation | 1;3;4;9 | html | ok | cn_article | 132 | 中华人民共和国企业所得税法实施条例 |
| cn.reg.iit | cn | regulation | 2 | html | ok | cn_article | 36 | 中华人民共和国个人所得税法实施条例 |
| cn.sta.2008-112 | cn | guidance | page_rates | html | ok | cn_item | 3 | 国家税务总局关于下发协定股息税率情况一览表的通知 |
| cn.sta.2009-81 | cn | guidance | 1 | html | ok | cn_item | 6 | 国家税务总局关于执行税收协定股息条款有关问题的通知（国税函〔2009〕81号） |
| cn.sta.2014-09 | cn | guidance | 6 | html | ok | cn_item | 5 | 国家税务总局关于依据实际管理机构标准实施居民企业认定有关问题的公告 |
| cn.sta.2014-67 | cn | guidance | 9 | html | ok | cn_article | 31 | 股权转让所得个人所得税管理办法（试行）（国家税务总局公告2014年第67号） |
| cn.sta.2015-07 | cn | guidance | 9 | html | ok | cn_item | 19 | 国家税务总局关于非居民企业间接转让财产企业所得税若干问题的公告 |
| cn.sta.2017-37 | cn | guidance | 9 | html | ok | cn_item | 17 | 国家税务总局关于非居民企业所得税源泉扣缴有关问题的公告 |
| cn.sta.2018-09 | cn | guidance | 5 | html | ok | cn_item | 12 | 国家税务总局关于税收协定中“受益所有人”有关问题的公告 |
| cn.sta.2018-09.interp | cn | guidance | 11 | html | ok | cn_item | 3 | 关于《国家税务总局关于税收协定中“受益所有人”有关问题的公告》的解读 |
| cn.sta.2019-35 | cn | guidance | 7 | html | ok | cn_article | 25 | 国家税务总局关于发布《非居民纳税人享受协定待遇管理办法》的公告 |
| cn.sta.2019-35.a01 | cn | attachment | 7 | xls | ok | whole | 1 | 非居民纳税人享受协定待遇信息报告表.xls |
| cn.sta.2025-04 | cn | guidance | 8 | html | ok | cn_item | 8 | 国家税务总局关于《中国税收居民身份证明》有关事项的公告 |
| cn.sta.2025-04.a01 | cn | attachment | 8 | pdf | ok | page | 1 | 中国税收居民身份证明.pdf |
| cn.sta.2025-04.a02 | cn | attachment | 8 | pdf | ok | page | 6 | 《中国税收居民身份证明》申请表.pdf |
| cn.sta.ssty | cn | page | page_treaties | html | ok | html_section | 7 | 税收条约 |
| hk.cap112 | hk | law | 1;2;4;9;10 | rtf | ok | hk_section | 643 | Inland Revenue Ordinance (Cap. 112) |
| hk.cap117 | hk | law | 9 | rtf | ok | hk_section | 196 | Stamp Duty Ordinance (Cap. 117) |
| hk.dipn.44 | hk | guidance | 5 | pdf | ok | numbered_para | 161 | DIPN 44 (Revised): Arrangement between the Mainland of China |
| hk.form.ir1313a | hk | form | 8 | pdf | ok | page | 5 | IR1313A Application for Certificate of Resident Status (Comp |
| hk.form.ir1313b | hk | form | 8 | pdf | ok | page | 4 | IR1313B Application for Certificate of Resident Status (Comp |
| hk.form.ir1314a | hk | form | 8 | pdf | ok | page | 2 | IR1314A Application for Certificate of Resident Status (Indi |
| hk.form.ir1314b | hk | form | 8 | pdf | ok | page | 2 | IR1314B Application for Certificate of Resident Status (Indi |
| hk.ird.ar72 | hk | guidance | 11 | html | ok | whole | 1 | IRD Advance Ruling Case No. 72 (foreign-sourced dividends: r |
| hk.ird.cor | hk | guidance | 6;8 | html | ok | html_section | 7 | IRD: Certificate of Resident Status |
| hk.ird.cor.faq | hk | guidance | 6;8 | html | ok | html_faq | 26 | IRD FAQ: Certificate of Resident Status |
| hk.ird.dta-list | hk | page | page_treaties | html | ok | whole | 1 | IRD: Comprehensive Double Taxation Agreements concluded |
| hk.ird.dta-rates | hk | page | page_rates | html | ok | whole | 1 | IRD: Tax Rates for Dividends, Interest, Royalties and Techni |
| id.dgt.article23 | id | page | 1;page_deadlines | html | ok | whole | 1 | Article 23 Income Tax |
| id.dgt.article26 | id | page | 1;7;page_deadlines | html | ok | whole | 1 | Income Tax - Article 26 (Income Tax for Foreign Taxpayers) |
| id.dgt.ease-taxation | id | page | 1;4;page_rates | html | ok | html_section | 7 | Ease of Doing Business in Taxation Cluster |
| id.dgt.individual-calculation | id | page | 2 | html | ok | html_section | 7 | Income Tax Calculation Mechanism Individual |
| id.dgt.residence-registration | id | regulation | 6 | html | ok | id_pasal | 465 | Petunjuk Pelaksanaan Administrasi Nomor Pokok Wajib Pajak, P |
| id.dgt.skd-spdn | id | guidance | 8 | html | ok | html_section | 3 | Surat Keterangan Domisili Subjek Pajak Dalam Negeri |
| id.dgt.treaty-index | id | page | page_treaties | html | ok | whole | 1 | Tax Treaty |
| id.per25-2018.treaty-procedure | id | regulation | 5;7 | pdf | ok | page | 17 | Regulation of the Director General of Taxes Number PER-25/PJ |
| id.tax-law-compilation-2022 | id | law | 1;2;3;4;9 | pdf | ok | page | 352 | Compilation Into Single Document Of Taxation Laws |
| il.btl.income-tax-ordinance-2026.he | il | law | 1;2;3;4;9;10 | pdf | ok | page | 165 | פקודת מס הכנסה [נוסח חדש] (קובץ מעודכן 2026) |
| il.btl.income-tax-ordinance.he | il | law | 1;2;3;4;9;10 | pdf | ok | page | 169 | פקודת מס הכנסה [נוסח חדש] |
| il.btl.withholding-dividends-regulations-2018.he | il | regulation | 1;2;7 | pdf | ok | page | 7 | תקנות מס הכנסה (ניכוי מריבית, מדיבידנד ומרווחים מסוימים), הת |
| il.india-embassy.bilateral-agreements.en | il | page | 11 | html | ok | html_section | 4 | Embassy of India in Israel: Bilateral Agreements |
| il.ird.hk-israel-agreement-info.en | il | page | 11 | html | ok | whole | 1 | Hong Kong Inland Revenue Department: Israel agreements |
| il.ird.hk-tax-agreement-negotiations.en | il | page | 11 | html | ok | whole | 1 | Hong Kong Inland Revenue Department: double taxation agreeme |
| il.ita.circular02-2026.dividend.he | il | guidance | 11 | pdf | ok | numbered_para | 45 | Israel Tax Authority circular 02/2026 on dividends taxed on  |
| il.ita.circular22-2004.beneficial-owner.he | il | guidance | 5 | pdf | ok | page | 10 | Israel Income Tax Circular 22/2004 Beneficial Owner |
| il.ita.form114.en | il | form | 7 | pdf | ok | page | 4 | Israel form A/114 nonresident withholding relief claim 2019 |
| il.ita.residency-form1348.2025.he | il | form | 6 | pdf | ok | page | 5 | 2025 tax residence declaration form 1348 for individuals cla |
| il.ita.withholding-booklet.2026.he | il | page | page_rates | pdf | ok | page | 32 | Israel Tax Authority monthly withholding booklet 2026 update |
| il.ita.withholding-deadlines.2026.he | il | page | page_deadlines | pdf | ok | page | 3 | Israel Tax Authority 2026 periodic reporting and payment dat |
| il.knesset.income-tax-amendment277-2024.he | il | law | 1;2;4 | pdf | ok | page | 16 | חוק ההתייעלות הכלכלית (תיקוני חקיקה להשגת יעדי התקציב לשנת ה |
| il.mofe.korea-israel-mli-status.ko | il | page | 11 | html | ok | html_section | 6 | Korean finance ministry MLI partner jurisdiction status |
| il.nts.korea-israel-treaty-response.en | il | page | 11 | json | ok | whole | 1 | Korean National Tax Service Israel tax treaty public data re |
| il.oecd.map-report.2023.en | il | page | 11 | pdf | ok | page | 441 | OECD MAP consolidated information 2023 Israel section |
| il.oecd.mli.signatories.20261112.en | il | page | 11 | pdf | ok | page | 6 | OECD MLI signatories and parties status 12 November 2026 |
| il.uae-mof.treaty-list.2023.ar | il | page | 11 | pdf | ok | page | 7 | UAE Ministry of Finance treaty list 2023 Israel entry |
| in.itd.act2025-scope | in | guidance | 1;2 | html | ok | html_section | 40 | Objective and scope of the New Act |
| in.itd.beneficial-owner-guide-2026 | in | guidance | 5 | pdf | ok | page | 4 | Step by Step Guide: Schedule FA and Schedule FSI |
| in.itd.domestic-company-2026 | in | guidance | 1 | html | ok | html_section | 4 | Domestic Company for AY 2026-27 |
| in.itd.dtaa-directory.20261031 | in | page | page_treaties | html | ok | whole | 1 | Treaties With Other Countries |
| in.itd.foreign-assets-2026 | in | guidance | 2;6 | pdf | ocr | page | 4 | Who should Disclose Foreign Asset/Income? |
| in.itd.foreign-income-guide.2018 | in | guidance | 1;2;6 | pdf | ok | numbered_para | 23 | Tax Treatment of Foreign Income of Persons Resident in India |
| in.itd.form15ca | in | form | 1 | html | ok | html_section | 7 | Form 15CA FAQs |
| in.itd.form41-dtaa | in | guidance | 7 | html | ok | html_section | 8 | Form 41 User Manual |
| in.itd.form42-trc | in | guidance | 8 | html | ok | html_section | 6 | Form 42 User Manual |
| in.itd.form67 | in | form | 1 | html | ok | html_section | 7 | Form 67 User Manual |
| in.itd.forms-transition2026 | in | guidance | 7 | html | ok | html_section | 39 | Income Tax Forms FAQs: transition to the Income-tax Act 2025 |
| in.itd.individual-rates-2026 | in | guidance | 2;page_rates | html | ok | html_section | 20 | Individual having Income from Business / Profession for AY 2 |
| in.itd.nonresident-faq | in | guidance | 6 | html | ok | html_section | 28 | Non Resident FAQs |
| in.itd.tax-calendar | in | page | page_deadlines | html | ok | html_section | 9 | Income Tax Department Tax Calendar |
| in.itd.tds-transition2026 | in | guidance | 1;7 | html | ok | html_section | 30 | Tax Payments FAQ: Income-tax Act 2025 transition |
| in.law.finance2026.gazette.en | in | law | 1;3 | pdf | ok | in_section | 213 | Finance Act 2026 (No. 4 of 2026): official Gazette |
| in.law.ita2025.fa2026.en | in | law | 1;2;3;4;9 | pdf | ok | in_section | 2807 | INCOME-TAX ACT, 2025 [AS AMENDED BY FINANCE ACT, 2026] |
| in.rules2026 | in | regulation | 4;7;9 | pdf | ok | in_section | 1574 | Income-tax Rules, 2026 |
| intl.arab-economic-unity.tax-convention.1997.ar | intl | treaty |  | pdf | scanned_or_empty | page | 0 | اتفاقية تجنب الازدواج الضريبي ومنع التهرب من الضرائب المفروض |
| intl.mli.notification-35-7b.hk.en | intl | treaty |  | pdf | ok | page | 4 | Hong Kong SAR (submitted by China): notifications under MLI  |
| intl.mli.positions.cn.en | intl | treaty |  | pdf | ok | page | 37 | The Full List of the Final Reservations and Notifications of |
| intl.mli.positions.il.deposit2018.en | intl | treaty |  | pdf | ok | en_article | 3 | Israel MLI reservations and notifications upon deposit in 20 |
| intl.mli.positions.in.deposit2019.en | intl | treaty |  | pdf | ok | en_article | 3 | India MLI reservations and notifications upon deposit 2019 |
| intl.mli.positions.jo.deposit2020.en | intl | page | 11 | pdf | ok | page | 19 | Jordan MLI reservations and notifications upon deposit |
| intl.mli.positions.kr.deposit2020.en | intl | treaty |  | pdf | ok | page | 26 | Republic of Korea MLI reservations and notifications upon de |
| intl.mli.positions.my.2022.en | intl | treaty |  | pdf | ok | page | 47 | Malaysia: Status of List of Reservations and Notifications |
| intl.mli.positions.sa.deposit2020.en | intl | treaty |  | pdf | ok | page | 45 | Saudi Arabia MLI reservations and notifications upon ratific |
| intl.mli.positions.sg.consolidated.en | intl | page | 11 | pdf | ok | page | 36 | Singapore MLI consolidated reservations and notifications |
| intl.mli.positions.th.en | intl | treaty |  | pdf | ok | page | 33 | Kingdom of Thailand: MLI reservations and notifications upon |
| intl.mli.positions.vn.deposit2023.en | intl | treaty |  | pdf | ok | page | 44 | Viet Nam MLI definitive reservations and notifications upon  |
| intl.mli.positions.vn.en | intl | treaty |  | pdf | ok | page | 44 | Socialist Republic of Viet Nam: MLI reservations and notific |
| intl.oecd.mli.en | intl | treaty |  | pdf | ok | en_article | 214 | Multilateral Convention to Implement Tax Treaty Related Meas |
| intl.oecd.mli.parties.20260915.en | intl | treaty |  | pdf | ok | page | 6 | Signatories and Parties to the Multilateral Convention to Im |
| intl.oecd.mtc2017.full | intl | guidance | 11 | pdf | ok | numbered_para | 217 | OECD Model Tax Convention on Income and on Capital 2017 (Ful |
| iq.fbr.pakistan-treaty-initialling.2023.en | iq | guidance | 11 | html | ok | whole | 1 | Pakistan and Iraq Sign Convention For Elimination of Double  |
| iq.gct.corporate-return-guide.ar | iq | guidance | 11 | html | ok | html_section | 25 | دليل ملىء تصريح ضريبة الشركات |
| iq.gct.direct-withholding-instructions.2007.ar | iq | regulation | 10 | html | ok | html_section | 4 | تعليمات الاستقطاع المباشر |
| iq.gct.double-tax-research.2010.ar | iq | guidance | 11 | html | ok | html_section | 135 | ازدواج ضريبي — الهيئة العامة للضرائب |
| iq.gct.income-tax-guide.ar | iq | guidance | 11 | html | ok | html_section | 30 | دليل ضريبة الدخل |
| iq.gct.income-tax-law.113.1982.ar | iq | law | 1;2;9;10 | html | ok | html_section | 38 | قانون ضريبة الدخل رقم 113 لسنة 1982 وتعديلاته |
| iq.gct.treaties-in-force.ar | iq | page | page_treaties | html | ok | html_section | 4 | مشاريع الاتفاقيات دخلت حيز التنفيذ |
| iq.gct.treaties-initialled.ar | iq | guidance | 11 | html | ok | html_section | 4 | مشاريع الاتفاقيات الموقعة بالأحرف الأولى |
| iq.mof.agreements.index.ar | iq | page | page_treaties | html | ok | html_section | 3 | الاتفاقيات المتخصصة المالية - تجنب الازدواج الضريبي |
| jo.chinatax.investment-tax-guide.2025.zh | jo | guidance | 11 | pdf | ok | cn_item | 23 | 中国居民赴约旦投资税收指南 |
| jo.istd.income-tax-law.2014.ar | jo | law | 1;2;4;9;10 | pdf | ok | page | 54 | قانون ضريبة الدخل رقم 34 لسنة 2014 وتعديلاته |
| jo.istd.income-tax-law.2014.en | jo | law | 1;2;9;10 | pdf | ok | page | 44 | Income Tax Law No. 34 of 2014 amended by Law No. 38 of 2018 |
| jo.istd.income-tax-law.articles.ar | jo | law | 1;2;9;10 | html | ok | whole | 1 | قانون ضريبة الدخل رقم 34 لسنة 2014 وتعديلاته - النص المنشور  |
| jo.istd.transfer-pricing-instructions.2021.ar | jo | regulation | 3 | pdf | ok | page | 15 | التعليمات التنفيذية رقم 3 لسنة 2021 الخاصة بالأسعار التحويلي |
| jo.istd.transfer-pricing-regulation.2021.ar | jo | regulation | 3 | pdf | ok | page | 16 | نظام الأسعار التحويلية لغايات ضريبة الدخل رقم 40 لسنة 2021 |
| jo.istd.treaty-list.en | jo | page | page_treaties | html | ok | whole | 1 | Agreements signed with the Jordanian government - Double tax |
| jo.istd.withholding-instructions.2019.ar | jo | regulation | 7 | pdf | ok | page | 11 | التعليمات التنفيذية رقم 2 لسنة 2019 تعليمات اقتطاع ضريبة الد |
| jo.jp.mof.tax-network.202604.en | jo | guidance | 11 | pdf | ok | page | 2 | Japan's Tax Convention Network as of April 2026 |
| jo.jp.mof.tax-network.202612.ja | jo | guidance | 11 | pdf | ok | page | 1 | 日本財務省 租税条約ネットワーク 2026年12月1日現在 |
| jo.oecd.cfc-indicator.2024.en | jo | guidance | 11 | txt | ok | whole | 1 | OECD corporate tax statistics: Jordan controlled foreign com |
| jo.oecd.global-forum.transparency.2025.en | jo | guidance | 11 | pdf | ok | numbered_para | 292 | Global Forum on Transparency and Exchange of Information for |
| jo.oecd.mli.parties.20261112.en | jo | guidance | 11 | pdf | ok | alias of il.oecd.mli.signatories.20261112.en | 0 | OECD MLI Signatories and Parties, status 12 November 2026 |
| jo.petra.constitutional-court.reg59.2024.ar | jo | guidance | 11 | html | ok | whole | 1 | Jordan Constitutional Court decision concerning Regulation 5 |
| jo.petra.employer-withholding-deadline.2016.ar | jo | page | 11 | html | ok | whole | 1 | الضريبة تدعو اصحاب العمل إلى اقتطاع ضريبة الافراد شهريا |
| jo.petra.fund-tax.cabinet.2025.ar | jo | guidance | 11 | html | ok | whole | 1 | Jordan news agency report on 2025 mutual investment fund tax |
| jo.petra.istd.filing-extension.2026.en | jo | guidance | 11 | html | ok | whole | 1 | ISTD extends tax deadline to Sunday as Saturday office hours |
| jo.uk.hmrc.treaty-relief-claim.en | jo | guidance | 7 | html | ok | html_section | 4 | Double Taxation Relief Manual: Jordan: relief from Jordanian |
| jo.vn.mofa.negotiation.2026.en | jo | guidance | 11 | html | ok | whole | 1 | Jordan regards Vietnam as key partner in Asia: House Speaker |
| jp.cta | jp | law | 1;4;9 | xml | ok | jp_article | 1128 | 法人税法（昭和40年法律第34号） |
| jp.cta.order | jp | law | 1;3 | xml | ok | jp_article | 1882 | 法人税法施行令（昭和40年政令第97号） |
| jp.gta | jp | law | 10 | xml | ok | jp_article | 719 | 国税通則法（昭和37年法律第66号） |
| jp.ita | jp | law | 1;2;9 | xml | ok | jp_article | 1007 | 所得税法（昭和40年法律第33号） |
| jp.ita.order | jp | law | 9 | xml | ok | jp_article | 1439 | 所得税法施行令（昭和40年政令第96号） |
| jp.mof.treaty-list | jp | page | page_treaties | html | ok | whole | 1 | 我が国の租税条約等の一覧 |
| jp.nta.2505 | jp | page | page_deadlines | html | ok | html_section | 10 | No.2505 源泉所得税及び復興特別所得税の納付期限と納期の特例 |
| jp.nta.2884 | jp | page | page_rates | html | ok | html_section | 11 | No.2884 非居住者等に対する源泉徴収・源泉徴収の税率 |
| jp.nta.2888 | jp | guidance | 7 | html | ok | html_section | 8 | No.2888 租税条約に関する届出書の提出（源泉徴収関係） |
| jp.nta.9205 | jp | guidance | 10 | html | ok | html_section | 10 | No.9205 延滞税について（国税庁タックスアンサー） |
| jp.nta.9210 | jp | guidance | 8 | html | ok | html_section | 8 | No.9210 居住者証明書の請求 |
| jp.nta.entai_wariai | jp | page | 10 | html | ok | none | 0 | 延滞税の割合（国税庁） |
| jp.nta.joyaku.form1 | jp | guidance | 7 | html | ok | html_section | 10 | A3-1 租税条約に関する届出（配当に対する所得税及び復興特別所得税の軽減・免除）［様式1］ |
| jp.nta.tsutatsu.cta.13-2-1 | jp | guidance | 1 | html | ok | jp_tsutatsu | 11 | 法人税基本通達 第13章の2 第1節 外貨建取引に係る会計処理等（13の2－1－1〜） |
| jp.nta.tsutatsu.cta.9-1-3 | jp | guidance | 9 | html | ok | jp_tsutatsu | 11 | 法人税基本通達 第9章 第1節 第3款 有価証券の評価損（9－1－13、9－1－14 市場有価証券等以外の株式の価額） |
| jp.nta.tsutatsu.ita.02 | jp | guidance | 6 | html | ok | html_section | 6 | 所得税基本通達 法第2条《定義》関係（住所の意義ほか） |
| jp.recon | jp | law | 1;2 | xml | ok | jp_article | 303 | 東日本大震災からの復興のための施策を実施するために必要な財源の確保に関する特別措置法（平成23年法律第117号） |
| jp.sma | jp | law | 2;3;9 | xml | ok | jp_article | 3788 | 租税特別措置法（昭和32年法律第26号） |
| kr.corporate-tax-act.20260701.ko | kr | law | 1;3;4;6;9 | pdf | ocr | kr_pdf_article | 823 | 법인세법 |
| kr.income-tax-act.20260701.ko | kr | law | 2;3;4;6;9 | pdf | ocr | kr_pdf_article | 1148 | 소득세법 |
| kr.itca | kr | law | 3;4 | html | ok | kr_page_article | 433 | 국제조세조정에 관한 법률 |
| kr.itca.enforcement-decree | kr | regulation | 3;4 | pdf | ok | page | 163 | ENFORCEMENT DECREE OF THE ADJUSTMENT OF INTERNATIONAL TAXES  |
| kr.nts.corporate-rate-2026 | kr | guidance | 1;page_rates | html | ok | html_section | 3 | 법인세 세율 (2026년 이후) |
| kr.nts.corporate-tax-overview | kr | guidance | 1 | html | ok | html_section | 7 | 법인세 개요 |
| kr.nts.filing-returns | kr | page | page_deadlines | html | ok | html_section | 3 | Filing returns |
| kr.nts.forms | kr | page | 8 | html | ok | html_section | 8 | Application Forms and English Certificates |
| kr.nts.global-income-faq | kr | guidance | 2 | html | ok | whole | 1 | Global income tax guidance |
| kr.nts.nonresident-wht | kr | guidance | 1 | html | ok | html_section | 3 | 비거주자 원천징수 |
| kr.nts.nonresident-wht-agent | kr | guidance | 1 | html | ok | html_section | 3 | 원천징수의무자 |
| kr.nts.nonresident-wht-rate | kr | guidance | 1 | html | ok | html_section | 3 | 원천징수세율 |
| kr.nts.tax-treaty-application | kr | form | 7 | pdf | ok | page | 13 | Application for Non-Taxation and Tax Exemption under the Tax |
| kr.nts.tax-treaty-index | kr | page | page_treaties | html | ok | whole | 1 | Tax Treaty |
| kw.cma.law22-2015.article150bis.ar | kw | law | 1 | pdf | ocr | page | 1 | Kuwait Law No. 22 of 2015, Articles 2–3 (securities returns  |
| kw.kdipa.appendices-2021.en | kw | guidance | 1 | pdf | ok | page | 31 | Investment guide appendices: Kuwait taxation |
| kw.kdipa.treaty-list-2022.en | kw | page | page_treaties | pdf | ok | numbered_para | 11 | Investment guide appendices: Kuwait tax agreements in force, |
| kw.mof.crs-tax-residency.en | kw | guidance | 6 | pdf | ok | page | 1 | Kuwait competent authority information on tax residency for  |
| kw.mof.foreign-dividend-refund-certification.ar | kw | guidance | 7 | pdf | ok | page | 1 | Certification of dividend-tax refund forms for government, p |
| kw.mof.income-tax-decree-and-bylaw.en | kw | law | 1;4;9;10 | pdf | ok | page | 45 | Kuwait Income Tax Decree No. 3 of 1955 as amended by Law No. |
| kw.mof.income-tax-executive-rules-2010.ar | kw | guidance | 7 | pdf | ok | page | 113 | Kuwait Ministry of Finance income tax executive rules and in |
| kw.mof.residence-certificate-conditions.ar | kw | guidance | 6;8 | html | ok | whole | 1 | Kuwait Ministry of Finance electronic tax services: conditio |
| kw.mof.tax-certificate-portal.ar | kw | guidance | 8 | pdf | ok | page | 58 | Tax certificate portal public user guide, version 3.0 |
| kw.mof.tax-procedures-2016.ar | kw | guidance | 6;7;8 | pdf | ok | page | 47 | Kuwait Ministry of Finance Tax Liability and Planning Depart |
| lb.cc.decisions.index.p8.ar | lb | guidance | 11 | html | ok | whole | 1 | قرارات دستورية القوانين: قرار تصحيح رقم 4/2024 |
| lb.chinatax.investment-tax-guide.2025.zh | lb | guidance | 11 | pdf | ok | page | 90 | 中国居民赴黎巴嫩投资税收指南 |
| lb.idal.treaty-matrix.2019.en | lb | page | page_treaties | pdf | ok | page | 3 | Double Taxation Treaties — Matrix of Conventions for the Avo |
| lb.institute.citizen-budget.2024.en | lb | guidance | 11 | pdf | ok | page | 19 | Citizen Budget: Budget Law 2024 |
| lb.institute.tax-legal-compendium.2023.en | lb | guidance | 11 | pdf | ok | page | 69 | Compendium of Tax Laws and Regulations |
| lb.mof.budget-law.144.2019.ar | lb | law | 1;10 | pdf | ok | page | 83 | قانون رقم 144 تاريخ 31 تموز 2019 - قانون الموازنة العامة وال |
| lb.mof.income-tax-law.144.1959.ar | lb | law | 1;2 | pdf | ok | page | 53 | قانون ضريبة الدخل، مرسوم اشتراعي رقم 144 تاريخ 12 حزيران 195 |
| lb.mof.residence-certificate-form.t1.ar | lb | form | 8 | pdf | ok | page | 1 | طلب إفادة إقامة ط1 |
| lb.mof.tax-procedures-law.44.2008.ar | lb | law | 10 | pdf | ok | page | 73 | قانون الإجراءات الضريبية رقم 44 تاريخ 11/11/2008 |
| lb.mof.treaty-refund-form.d14.ar | lb | form | 7 | pdf | scanned_or_empty | none | 0 | طلب استرداد ضريبة تطبيقاً لإتفاقية تجنب الإزدواج الضريبي |
| lb.pcm.budget-law.40.2026.ar | lb | law | 1;9 | pdf | scanned_or_empty | page | 0 | قانون رقم 40: الموازنة العامة للعام 2026 |
| mv.gazette.income-tax-act.2019.dv | mv | law | 1;2;3;4;9 | pdf | ok | page | 126 | އާމްދަނީން ޓެކްސް ނެގުމުގެ ޤާނޫނު 25/2019 |
| mv.gazette.income-tax-amendment.2021.dv | mv | law | 1;2;3;9 | pdf | ok | page | 33 | ޤާނޫނު ނަންބަރު 15/2021 |
| mv.gazette.tax-admin-amendment4.2026.dv | mv | law | 10 | pdf | ok | page | 61 | Tax Administration Act fourth amendment Law 15/2026 |
| mv.gazette.tax-admin-amendment5.2026.dv | mv | law | 10 | pdf | ok | page | 5 | Tax Administration Act fifth amendment Law 20/2026 |
| mv.gazette.tax-admin-regulation-amendment8.2026.dv | mv | regulation | 10 | pdf | ok | page | 18 | Tax Administration Regulation eighth amendment 2026/R-104 |
| mv.ird.hk-mv-entry.2026.en | mv | guidance | 11 | html | ok | whole | 1 | Hong Kong tax pacts with Jordan, Maldives and Rwanda come in |
| mv.mira.income-tax-act.2021.en | mv | law | 1;2;3;4;9 | pdf | ok | page | 81 | Income Tax Act (Consolidated) |
| mv.mira.individual-residence.2026.en | mv | guidance | 6 | html | ok | html_section | 4 | Am I a tax resident of the Maldives? |
| mv.mira.nwt-overview.2026.en | mv | page | page_rates;page_deadlines | html | ok | html_section | 7 | Non-resident Withholding Tax |
| mv.mira.nwt-return-guide.2024.en | mv | guidance | 7 | pdf | ok | page | 11 | How to complete the Non-resident Withholding Tax Return (MIR |
| mv.mira.tax-admin-act.2020.en | mv | law | 10 | pdf | ok | page | 64 | Tax Administration Act consolidated through third amendment  |
| mv.mira.tax-residency-request.2025.en | mv | page | 8 | html | ok | whole | 1 | Request for Tax Residency Certificate |
| mv.mira.treaties.archive.2024.dv | mv | page | page_treaties | html | ok | whole | 1 | މުއާހަދާތައް |
| my.finance-act862.2024 | my | law | 1;2;8 | pdf | ok | my_section | 50 | Finance Act 2024 (Act 862) |
| my.hasil.be2025.explanatory | my | guidance | 1;2;8 | pdf | ok | page | 36 | HASiL Form BE explanatory notes for Year of Assessment 2025 |
| my.hasil.dta-index | my | page | page_treaties | html | ok | whole | 1 | PPPDK Menyeluruh |
| my.hasil.e-residence | my | guidance | 6;7;8 | html | ok | html_section | 8 | Sijil Taraf Mastautin / e-Residence |
| my.hasil.foreign-income-2024 | my | guidance | 1 | pdf | ok | numbered_para | 21 | Guidelines on Tax Treatment in Relation to Income Received f |
| my.hasil.wht | my | page | page_deadlines | html | ok | html_section | 3 | Cukai Pegangan |
| my.hasil.wht-rates | my | page | page_rates | html | ok | whole | 1 | Kadar Cukai Pegangan PPPDK |
| my.ita1967 | my | law | 1;2;4;9 | pdf | ok | my_section | 2355 | Income Tax Act 1967 (Act 53) |
| my.ita1967.updated2026.en | my | law | 1;2;4;8;9 | pdf | ok | my_section | 2387 | Income Tax Act 1967 (Act 53), online updated text as at 1 Ja |
| my.pua148.2025.dividend-income | my | regulation | 1;2 | pdf | ok | my_section | 18 | Income Tax (Determination of Chargeable Income of an Individ |
| my.pua157.2024.foreign-dividends-amendment | my | regulation | 1;2 | pdf | ok | my_section | 12 | Income Tax (Exemption) (No. 6) Order 2022 (Amendment) Order  |
| my.pua235.2022.foreign-dividends | my | regulation | 1;2 | pdf | ok | my_section | 24 | Income Tax (Exemption) (No. 6) Order 2022, P.U.(A)235/2022 |
| my.pua451.2024.individual-fsi-extension | my | regulation | 2 | pdf | ok | my_section | 8 | Income Tax (Exemption) (No. 5) Order 2022 (Amendment) Order  |
| np.cn.sta.nepal-treaty-entry.2011.zh | np | guidance | 11 | html | ok | whole | 1 | 国家税务总局关于《中华人民共和国政府和尼泊尔王国政府关于对所得避免双重征税和防止偷漏税的协定》及议定书生效执行的公告 |
| np.dor.dtaa-clarification.2022.en | np | guidance | 11 | pdf | ok | page | 1 | Strategic Road Connectivity and Trade Improvement Project: C |
| np.gazette.finance-ordinance.2083.ne | np | law | 11 | pdf | scanned_or_empty | page | 0 | अर्थ सम्बन्धी केही नेपाल ऐनलाई संशोधन गर्ने अध्यादेश, २०८३ |
| np.gazette.share-gains-relief.2083.ne | np | law | 9 | pdf | scanned_or_empty | page | 0 | लाभ रकममा कर छुट सम्बन्धी (अतिरिक्ताङ्क ४०, प्रकाशित मिति २० |
| np.in.embassy.investor-handbook.2026.en | np | guidance | 11 | pdf | ok | numbered_para | 11 | Invest in Nepal: A Handbook for Indian Investors 2026 |
| np.ird.finance-act.2083.ne | np | law | 11 | pdf | scanned_or_empty | page | 0 | आर्थिक ऐन, २०८३ (राजपत्रमा प्रकाशित मिति २०८३।०३।३०) |
| np.ird.income-tax-act.2058.en | np | law | 1;2;4;9;10 | pdf | ok | page | 241 | The Income Tax Act, 2002 (2058) |
| np.ird.income-tax-act.2058.fa2082.ne | np | law | 1;2;4;9;10 | pdf | ok | page | 247 | आयकर ऐन, २०५८ (आर्थिक ऐन,२०८२ ले गरेको संशोधन सहित) |
| np.ird.income-tax-directive.2066.fa2081.ne | np | guidance | 3;6;8;11 | pdf | ok | numbered_para | 225 | आयकर निर्देशिका, २०६६ (पाँचौ संशोधन, २०८१ सहित) |
| np.ird.treaties.index.en | np | page | page_treaties | html | ok | whole | 1 | Treaty and Agreement |
| np.ird.treaty-compilation.2016.en | np | guidance | 11 | pdf | ok | numbered_para | 12 | Double Taxation Avoidance Agreements Compilation |
| np.ird.withholding.faq.ne | np | page | page_deadlines | html | ok | html_section | 1221 | Inland Revenue Department withholding tax frequently asked q |
| np.ird.withholding.rates.2083.ne | np | page | page_rates | pdf | ok | page | 6 | भुक्तानीमा अग्रीम कर कट्टी दर (आ.व. २०८३/८४) |
| np.kr.nts.dividend-mfn.2012.ko | np | guidance | 11 | html | ok | whole | 1 | 한-네팔 조세조약상 배당 제한세율 인하 |
| np.kr.nts.treaty-index.2026.ko | np | page | 11 | html | ok | html_section | 8 | 이중과세방지협정 체결 현황 - 시행국 |
| np.lawcommission.finance-ordinance.2083.ne | np | law | 9;11 | pdf | ok | page | 17 | अर्थ सम्बन्धी केही नेपाल ऐनलाई संशोधन गर्ने अध्यादेश, २०८३ |
| np.moljpa.finance-act.2083.ne | np | law | 9 | doc | ok | whole | 1 | आर्थिक ऐन, २०८३ |
| np.moljpa.finance-ordinance.2083.ne | np | law | 11 | doc | ok | whole | 1 | अर्थ सम्बन्धी केही नेपाल ऐनलाई संशोधन गर्ने अध्यादेश, २०८३ |
| np.moljpa.income-tax-act.2058.2083.editable.ne | np | law | 1;2;3;4;9;10 | doc | ok | whole | 1 | आयकर ऐन, २०५८ |
| np.moljpa.income-tax-act.2058.2083.ne | np | law | 1;2;3;4;9;10 | pdf | ok | page | 262 | आयकर ऐन, २०५८ (संवत् २०८३ साल साउन मसान्तसम्म भएका संशोधन मि |
| np.nepalgov.finance-ordinance-comparison.2083.ne | np | guidance | 11 | pdf | ok | numbered_para | 9 | अर्थ सम्बन्धी केही नेपाल ऐनलाई संशोधन गर्ने अध्यादेश, २०८३ |
| np.opmcm.cabinet-decisions.bhadra.2083.ne | np | guidance | 11 | pdf | ok | numbered_para | 48 | नेपाल सरकार, मन्त्रिपरिषद्का निर्णयहरू — भदौ २०८३ |
| np.sebon.quarterly-progress.2083-84.q1.ne | np | guidance | 11 | pdf | ok | numbered_para | 32 | बोर्डको आर्थिक वर्ष २०८३।८४ को प्रथम त्रैमासिक प्रगति प्रतिव |
| np.th.rd.dta-directory.2026.en | np | guidance | 11 | html | ok | whole | 1 | Double Tax Agreement (DTA) |
| np.th.rd.nepal-treaty-intro.en | np | guidance | 11 | html | ok | whole | 1 | Introduction: Nepal Double Tax Agreement |
| np.treasury.finance-act.2083.income-tax-extract.ne | np | law | 11 | pdf | ok | page | 18 | आर्थिक ऐन २०८३ (आयकर ऐनमा संशोधन) |
| om.cbo.beneficial-ownership.aml-guidance.2022.en | om | guidance | 11 | pdf | ok | page | 34 | Beneficial Ownership Guidance for AML and CFT |
| om.china-sta.investment-tax-guide.2023.zh | om | guidance | 11 | pdf | ok | page | 83 | 中国居民赴阿曼投资税收指南 |
| om.fm.royal-decree.105-2026.ar | om | page | 11 | html | ok | html_section | 14 | Royal Decree 105/2026 on top-up tax in Oman Financial Centre |
| om.govom.income-withholding-refund.en | om | guidance | 11 | html | ok | html_section | 9 | Request refund of income tax and withholding tax |
| om.govom.residency-certificate.company.en | om | guidance | 8 | html | ok | html_section | 10 | Get tax residency certificate for taxpayers |
| om.govom.residency-certificate.individual.en | om | guidance | 8 | html | ok | html_section | 10 | Get tax residency certificate for individuals |
| om.mjla.gazette.1658.decision180-2026.ar | om | page | 11 | pdf | ok | page | 468 | Official Gazette issue 1658 including Tax Authority Decision |
| om.mjla.income-tax-regulation-amendment.180-2026.ar | om | regulation | 1 | pdf | ok | page | 1 | Tax Authority Decision 180/2026 amending the Executive Regul |
| om.mjla.income-tax-regulation-amendment.313-2025.ar | om | regulation | 1 | pdf | ok | page | 1 | Tax Authority Decision 313/2025 amending the Executive Regul |
| om.mjla.top-up-tax-amendment.101-2026.ar | om | law | 1 | pdf | ok | page | 13 | Royal Decree 101/2026 amending the Top-up Tax Law on Entitie |
| om.mjla.top-up-tax-law.70-2024.ar | om | law | 1 | pdf | ok | page | 12 | Royal Decree 70/2024 issuing the Top-up Tax Law on Entities  |
| om.oecd.mli-position.en | om | page | 11 | pdf | ok | page | 30 | Oman provisional MLI reservations and notifications at signa |
| om.oecd.mli-position.instrument.2020.en | om | page | 11 | pdf | ok | page | 21 | Oman MLI reservations and notifications on deposit of instru |
| om.oecd.transparency-peer-review.2025.en | om | guidance | 11 | pdf | ok | numbered_para | 443 | OECD Global Forum Oman peer review 2025 |
| om.taxauthority.executive-regulation.2012.ar | om | regulation | 1 | pdf | ok | page | 134 | Ministerial Decision 30/2012 issuing the Executive Regulatio |
| om.taxauthority.executive-regulation.2019.ar | om | regulation | 1 | pdf | ok | page | 29 | قرار وزاري رقم ١٤ / ٢٠١٩ بإصدار تعديلات على بعض أحكام اللائح |
| om.taxauthority.income-tax-faq.en | om | page | page_rates;page_deadlines | html | ok | html_section | 16 | Oman Tax Authority income tax frequently asked questions |
| om.taxauthority.income-tax-law.2017.ar | om | law | 1;4;9;10 | pdf | ok | page | 94 | Oman Income Tax Law Arabic official historical edition |
| om.taxauthority.income-tax-law.ar | om | law | 1;4;9;10 | pdf | ok | page | 85 | قانون ضريبة الدخل |
| om.taxauthority.income-tax-law.en | om | law | 1;4;9;10 | pdf | ok | page | 118 | Income Tax Law consolidated English translation |
| om.taxauthority.map-guidance.en | om | guidance | 7 | pdf | ok | numbered_para | 9 | Oman Tax Authority mutual agreement procedure guidelines |
| om.taxauthority.personal-income-tax-faq.en | om | guidance | 6;11 | html | ok | html_section | 19 | Oman Tax Authority personal income tax FAQs |
| om.taxauthority.pit-law-announcement.2025.en | om | guidance | 11 | html | ok | whole | 1 | Issuance of Personal Income Tax Law |
| om.taxauthority.pit-law.2025.ar | om | law | 2 | pdf | ok | page | 25 | Royal Decree 56/2025 issuing the Personal Income Tax Law |
| om.taxauthority.residency-certificate.company.en | om | guidance | 8 | pdf | ok | page | 5 | Tax residency certificate service guideline for companies |
| om.taxauthority.residency-certificate.individual.en | om | guidance | 8 | pdf | ok | page | 5 | Tax residency certificate service guideline for individuals |
| om.taxauthority.russia-treaty-cfc-reference.en | om | page | 11 | pdf | ok | numbered_para | 10 | Oman Russia tax agreement and protocol: CFC reference |
| om.taxauthority.top-up-tax-amendment.101-2026.en | om | law | 1 | pdf | ok | page | 12 | Royal Decree 101/2026 amending the Top-up Tax Law: Tax Autho |
| om.taxauthority.top-up-tax.original.70-2024.ar | om | law | 1 | pdf | ok | page | 5 | Royal Decree 70/2024 and original Top-up Tax Law, Official G |
| om.taxauthority.treaty-list | om | page | page_treaties | html | ok | whole | 1 | Double Tax Agreements |
| om.taxauthority.treaty-open-data.2026.en | om | page | 11 | xlsx | ok | whole | 1 | Open data: countries that signed double taxation agreements |
| om.taxauthority.treaty-wht-rates.en | om | page | page_rates | pdf | ok | page | 2 | Summary of WHT rates under Oman tax treaties in force |
| om.taxauthority.withholding-certificate-service.en | om | guidance | 11 | html | ok | html_section | 5 | Withholding Tax Certificate service guidance |
| om.taxauthority.withholding-guidance.en | om | guidance | 11 | html | ok | whole | 1 | Oman Tax Authority withholding tax guidance |
| pk.fbr.income-tax-ordinance-index | pk | page | 1;2;3;4;9;10 | html | ok | whole | 1 | Income Tax Ordinance, 2001 official current-version index |
| pk.fbr.income-tax-rules-index | pk | page | 6;7;8;page_deadlines | html | ok | whole | 1 | Income Tax Rules, 2002 official current-version index |
| pk.fbr.treaty-list | pk | page | page_treaties | html | ok | whole | 1 | Federal Board of Revenue bilateral full-scope tax treaties |
| pk.fbr.withholding-rate-card | pk | page | page_rates | html | ok | whole | 1 | Withholding Tax Rate Cards |
| pk.ito2001.current2026.en | pk | law | 1;2;3;4;9;10 | pdf | ok | page | 839 | Income Tax Ordinance, 2001 amended through 30 June 2026 |
| pk.itr2002.current2026.en | pk | regulation | 5;6;7;8;page_deadlines | pdf | ok | page | 1198 | Income Tax Rules, 2002 amended through 15 September 2026 |
| qa.cabinet.decision3-2026.restructuring.ar | qa | regulation | 9 | pdf | ok | page | 5 | Council of Ministers Decision No. 3 of 2026 on tax benefits  |
| qa.gta.agreements-api.ar | qa | page | page_treaties | json | ok | whole | 1 | Qatar General Tax Authority bilateral agreements map, Arabic |
| qa.gta.agreements-api.en | qa | page | page_treaties | json | ok | whole | 1 | Qatar General Tax Authority bilateral agreements map |
| qa.gta.capital-gains-guide-2026.ar | qa | guidance | 7;9 | pdf | ok | page | 37 | General Tax Authority Taxpayer Guide Regarding the Capital G |
| qa.gta.capital-gains-guide-2026.en | qa | guidance | 7;9 | pdf | ok | page | 38 | General Tax Authority Taxpayer Guide Regarding the Capital G |
| qa.gta.income-tax-law-regulations-2024.ar | qa | law | 1;2;3;4;9;10 | pdf | ok | page | 44 | Qatar Income Tax Law No. 24 of 2018 and its Executive Regula |
| qa.gta.income-tax-law-regulations-2024.en | qa | law | 1;2;3;4;9;10 | pdf | ok | page | 44 | Qatar Income Tax Law No. 24 of 2018 and its Executive Regula |
| qa.gta.pillar-two-registration-faq-2026.en | qa | guidance | 3;4;10 | pdf | ok | page | 23 | Qatar Pillar Two Framework Registration Frequently Asked Que |
| qa.gta.pillar-two-regulations-2026.ar | qa | regulation | 3;4;10 | pdf | ok | page | 58 | Qatar Council of Ministers Decision No. 2 of 2026 on Global  |
| qa.gta.pillar-two-regulations-2026.en | qa | regulation | 3;4;10 | pdf | ok | page | 74 | Qatar Council of Ministers Decision No. 2 of 2026 on Global  |
| qa.gta.residence-certificate-manual-2020.en | qa | guidance | 8 | pdf | ok | page | 28 | General Tax Authority Request for Tax Residency Certificate  |
| qa.gta.tax-information.en | qa | page | 7;page_rates;page_deadlines | html | ok | html_section | 37 | Qatar General Tax Authority tax information and withholding  |
| qa.law22-2024.amendment.ar | qa | law | 1;3;4;10 | pdf | ok | page | 7 | Qatar Law No. 22 of 2024 amending Income Tax Law No. 24 of 2 |
| qa.moj.cabinet-decision3-2026.ar | qa | regulation | 9 | xml | ok | whole | 1 | قرار مجلس الوزراء رقم (3) لسنة 2026 بشأن الميزة الضريبية الم |
| qa.moj.cabinet-decision4-2026.ar | qa | regulation | 4;7 | xml | ok | whole | 1 | قرار مجلس الوزراء رقم (4) لسنة 2026 بتعديل بعض أحكام اللائحة |
| qa.moj.law11-2022.ar | qa | law | 1;2;3;4;9;10 | xml | ok | whole | 1 | قانون رقم (11) لسنة 2022 بتعديل بعض أحكام قانون الضريبة على  |
| qa.moj.law22-2024.ar | qa | law | 3;4;10 | xml | ok | whole | 1 | قانون رقم (22) لسنة 2024 بتعديل بعض أحكام قانون الضريبة على  |
| qa.moj.law24-2018.ar | qa | law | 1;2;3;4;6;9;10 | xml | ok | whole | 1 | قانون رقم (24) لسنة 2018 بإصدار قانون الضريبة على الدخل |
| qa.oecd.indonesia-mli-position-2023 | qa | guidance | 11 | pdf | ok | numbered_para | 61 | Indonesia MLI Position deposited 27 November 2023 |
| qa.oecd.mli-entry-confirmation-2023 | qa | guidance | 11 | pdf | ok | page | 5 | OECD Additional Information: confirmation of entry into forc |
| qa.oecd.mli-position-2021 | qa | guidance | 11 | pdf | ok | page | 48 | Qatar MLI Position deposited 25 November 2021 |
| qa.oecd.transparency-review-2017 | qa | guidance | 11 | pdf | ok | page | 110 | Global Forum on Transparency and Exchange of Information for |
| sa.gstc.decisions-income-tax-2023.en | sa | guidance | 11 | pdf | ok | page | 547 | Tax Committees Decisions for 2023 - Income Tax |
| sa.gstc.decisions-tax-2025.en | sa | guidance | 11 | pdf | ok | numbered_para | 13 | Compendium of Decisions Issued by the Tax Committees for the |
| sa.gstc.decisions-wht-2023.en | sa | guidance | 11 | pdf | ok | page | 475 | Tax Committees Decisions for 2023 - Withholding Tax |
| sa.income-tax-law.ar | sa | law | 1;2;3;4;9;10 | pdf | ok | page | 35 | نظام ضريبة الدخل |
| sa.income-tax-law.en | sa | law | 1;2;3;4;9;10 | pdf | ok | page | 30 | Income Tax Law, official English translation (archived) |
| sa.income-tax-regulation.ar | sa | regulation | 1;2;3;4;9;10 | pdf | ok | page | 45 | اللائحة التنفيذية لنظام ضريبة الدخل |
| sa.mof.decision-25-2023-annex.ar | sa | regulation | 1 | html | ok | whole | 1 | تعديل اللائحة التنفيذية لجباية الزكاة ونظام ضريبة الدخل |
| sa.mof.decision-25-2023.ar | sa | regulation | 1 | html | ok | whole | 1 | قرار وزير المالية رقم 25 لسنة 1445هـ لتعديل اللائحة التنفيذي |
| sa.thai-mfa.economic-brief-2008.th | sa | guidance | 11 | pdf | ok | page | 9 | Economic background of the Kingdom of Saudi Arabia, Royal Th |
| sa.thai-revenue.annual-report-2022.en | sa | guidance | 11 | pdf | ok | numbered_para | 14 | Thailand Revenue Department Annual Report 2022 |
| sa.zatca.dtaa-application.ar | sa | guidance | 7 | html | ok | whole | 1 | تطبيق اتفاقيات تجنب الازدواج الضريبي |
| sa.zatca.dtaa-application.en | sa | guidance | 7 | html | ok | whole | 1 | Double Taxation Avoidance Agreements Application |
| sa.zatca.dtaa-circular-2025.ar | sa | guidance | 5;7 | pdf | ok | page | 18 | نشرة ضريبية تطبيق استقطاع الضريبة وفقا لاتفاقيات تجنب الازدو |
| sa.zatca.dtaa-circular-2025.en | sa | guidance | 5;7 | pdf | ok | numbered_para | 10 | Tax Circular WHT Implementation Under Double Taxation Agreem |
| sa.zatca.eliminating-double-taxation.ar | sa | guidance | 1;7 | pdf | ok | page | 15 | دليل التخلص من الازدواج الضريبي |
| sa.zatca.income-tax-guide-2026.ar | sa | guidance | 1;2;9;10 | pdf | ok | page | 10 | الدليل الإرشادي المبسط لضريبة الدخل، الإصدار الثاني، مايو 20 |
| sa.zatca.income-tax-guide-2026.en | sa | guidance | 1;2;9;10 | pdf | ok | page | 11 | Simplified Guideline for Income Tax, second edition May 2026 |
| sa.zatca.residence-entity.ar | sa | guidance | 8 | html | ok | whole | 1 | شهادة الإقامة الضريبية وضريبة الاستقطاع |
| sa.zatca.residence-entity.en | sa | guidance | 8 | html | ok | whole | 1 | Tax Residency and Withholding Tax Certificate for Entities |
| sa.zatca.residence-individual.ar | sa | guidance | 8 | html | ok | whole | 1 | شهادة الإقامة الضريبية للأفراد |
| sa.zatca.residence-individual.en | sa | guidance | 8 | html | ok | whole | 1 | Tax Residency Certificate for Individuals |
| sa.zatca.treaty-index | sa | page | page_treaties | html | ok | whole | 1 | Tax and Customs Agreements |
| sa.zatca.treaty-list-api | sa | page | page_treaties | json | ok | whole | 1 | ZATCA Tax and Customs Agreements public directory data |
| sa.zatca.wht-guide-2026.ar | sa | guidance | 6;page_rates;page_deadlines | pdf | ok | page | 49 | الدليل الإرشادي العام لاستقطاع الضريبة الإصدار الثاني مايو 2 |
| sa.zatca.wht-guide-2026.en | sa | guidance | 6;page_rates;page_deadlines | pdf | ok | page | 43 | General Guideline for Withholding Tax, second edition May 20 |
| sg.iras.cor | sg | guidance | 6;8 | html | ok | html_section | 6 | IRAS: Tax residency of a company / Certificate of Residence |
| sg.iras.cor.apply | sg | guidance | 8 | html | ok | html_section | 12 | IRAS: Applying for a Certificate of Residence / Tax Reclaim  |
| sg.iras.dta-list | sg | page | page_treaties | html | ok | whole | 1 | IRAS: List of DTAs, Limited DTAs and EOI Arrangements |
| sg.iras.etax.dta | sg | guidance | 11 | pdf | ok | numbered_para | 129 | IRAS e-Tax Guide: Avoidance of Double Taxation Agreements (D |
| sg.iras.etax.fsi | sg | guidance | 1 | pdf | ok | numbered_para | 30 | IRAS e-Tax Guide: Tax Exemption for Foreign-Sourced Income ( |
| sg.iras.stamp.shares | sg | guidance | 9 | html | ok | html_section | 8 | IRAS: Stamp Duty for Shares - Buying or Acquiring Shares |
| sg.iras.wht-rates | sg | page | page_rates | html | ok | whole | 1 | IRAS: Types of payment and withholding tax rates |
| sg.ita1947 | sg | law | 1;2;4;9;10 | html | ok | sso_section | 358 | Income Tax Act 1947 |
| th.mof.fx.2548 | th | guidance | 1 | html | ok | th_clause | 12 | ประกาศกระทรวงการคลัง เรื่อง อัตราแลกเปลี่ยนเงินตราต่างประเทศ |
| th.rc1.th | th | law | 1 | html | ok | th_section | 21 | ประมวลรัษฎากร ลักษณะ 1 ข้อความเบื้องต้น มาตรา 5-13 |
| th.rc2.th | th | law | 10 | html | ok | th_section | 23 | ประมวลรัษฎากร หมวด 2 วิธีการเกี่ยวแก่ภาษีอากรประเมิน มาตรา 1 |
| th.rc3.rates.th | th | law | 1 | html | ok | whole | 1 | ประมวลรัษฎากร บัญชีอัตราภาษีเงินได้ (ท้ายหมวด 3) |
| th.rc3a.en | th | law | 1;2;9 | html | ok | th_section | 120 | Revenue Code, Chapter 3 Income Tax, Sections 38-64 (English  |
| th.rc3a.th | th | law | 1;2;9 | html | ok | th_section | 128 | ประมวลรัษฎากร หมวด 3 ภาษีเงินได้ มาตรา 38-64 |
| th.rc3b.en | th | law | 1;9 | html | ok | th_section | 75 | Revenue Code, Chapter 3 Income Tax, Sections 65-76 (English  |
| th.rc3b.th | th | law | 1;9 | html | ok | th_section | 90 | ประมวลรัษฎากร หมวด 3 ภาษีเงินได้ มาตรา 65-76 |
| th.rc6.stamp.th | th | law | 9 | html | ok | whole | 1 | ประมวลรัษฎากร บัญชีอัตราอากรแสตมป์ (ท้ายหมวด 6) |
| th.rd.cor-company | th | guidance | 8 | html | ok | whole | 1 | Certificate of Residence (Company) |
| th.rd.cor-individual | th | guidance | 8 | html | ok | whole | 1 | Certificate of Residence (Individual Taxpayer) |
| th.rd.dta-list | th | page | page_treaties | html | ok | whole | 1 | Double Tax Agreement (DTA) |
| th.rd.foreign-company | th | page | page_rates;page_deadlines | html | ok | whole | 1 | Income Tax Guide for Foreign Company |
| th.rd.p132-2548 | th | guidance | 1 | html | ok | th_clause | 37 | คำสั่งกรมสรรพากร ที่ ป.132/2548 (การคำนวณเงินตราต่างประเทศเป |
| th.rd.ruling.0811-6620 | th | guidance | 11 | html | ok | whole | 1 | หนังสือตอบข้อหารือ กค 0811/6620 (เงินเพิ่มตามมาตรา 27) |
| th.rd10.en | th | regulation | 1 | pdf | ok | th_section | 61 | Royal Decree issued under the Revenue Code Governing Exempti |
| th.rd442.th | th | regulation | 1 | html | ok | th_section | 7 | พระราชกฤษฎีกาออกตามความในประมวลรัษฎากร ว่าด้วยการยกเว้นรัษฎา |
| treaty.ae-cn.1993.en | ae-cn | treaty |  | pdf | ok | en_article | 118 | Agreement between China and the United Arab Emirates for the |
| treaty.ae-cn.1993.mli.en | ae-cn | treaty |  | pdf | ok | en_article | 123 | Synthesised text of the MLI and the China–United Arab Emirat |
| treaty.ae-hk.2014.en | ae-hk | treaty |  | pdf | ok | page | 1 | Agreement between Hong Kong and the United Arab Emirates for |
| treaty.ae-hk.2014.mli.en | ae-hk | treaty |  | pdf | ok | en_article | 118 | Synthesised text of the MLI and the Hong Kong–United Arab Em |
| treaty.ae-id.2019.en | ae-id | treaty |  | pdf | ocr | en_article | 147 | Agreement between Indonesia and the United Arab Emirates for |
| treaty.ae-il.2021.published-text.en | ae-il | treaty |  | pdf | ok | en_article | 139 | Israel United Arab Emirates published convention and protoco |
| treaty.ae-in.1992.mli.en | ae-in | treaty |  | pdf | ocr | en_article | 137 | India–United Arab Emirates Double Taxation Agreement |
| treaty.ae-in.1992.p1.en | ae-in | treaty |  | pdf | ok | en_article | 6 | First Protocol to the India–United Arab Emirates Double Taxa |
| treaty.ae-in.1992.p2.en | ae-in | treaty |  | pdf | ocr | page | 4 | Second Protocol to the India–United Arab Emirates Double Tax |
| treaty.ae-iq.2017.original.ar | ae-iq | treaty |  | pdf | ok | page | 30 | اتفاقية تجنب الازدواج الضريبي ومنع التهرب المالي بما يختص با |
| treaty.ae-jp.2013.convention.mof.en | ae-jp | treaty |  | pdf | ok | en_article | 126 | CONVENTION BETWEEN JAPAN AND THE UNITED ARAB EMIRATES FOR TH |
| treaty.ae-jp.2013.mli.en | ae-jp | treaty |  | htm | ok | whole | 1 | Application of the MLI to the Tax Treaty between Japan and t |
| treaty.ae-jp.2013.summary.en | ae-jp | treaty |  | htm | ok | whole | 1 | Key Points of the Tax Convention with the United Arab Emirat |
| treaty.ae-kr.2019.en | ae-kr | treaty |  | html | ok | en_article | 136 | Convention between the Republic of Korea and the United Arab |
| treaty.ae-lb.1998.original.ar | ae-lb | treaty |  | pdf | scanned_or_empty | page | 0 | اتفاقية بين الجمهورية اللبنانية ودولة الإمارات العربية المتح |
| treaty.ae-mv.2017.original.en | ae-mv | treaty |  | pdf | ocr | en_article | 126 | Agreement between Maldives and the United Arab Emirates for  |
| treaty.ae-my.1995.en | ae-my | treaty |  | pdf | ocr | en_article | 117 | United Arab Emirates–Malaysia Double Taxation Agreement |
| treaty.ae-om.mof.treaty-dashboard.2026.en | ae-om | treaty |  | html | ok | whole | 1 | UAE Ministry of Finance international treaties dashboard |
| treaty.ae-pk.fbr.en | ae-pk | treaty |  | pdf | ok | en_article | 108 | Pakistan–United Arab Emirates income tax agreement |
| treaty.ae-sa.2018.ar | ae-sa | treaty |  | pdf | ok | page | 30 | اتفاقية تجنب الازدواج الضريبي بين المملكة العربية السعودية و |
| treaty.ae-sg.1995.mli.en | ae-sg | treaty |  | pdf | ok | en_article | 171 | Singapore–United Arab Emirates Double Taxation Agreement, as |
| treaty.ae-th.2000.en | ae-th | treaty |  | pdf | ocr | en_article | 119 | Agreement between the Kingdom of Thailand and the United Ara |
| treaty.ae-vn.2009.en | ae-vn | treaty |  | pdf | ok | en_article | 124 | Agreement between the United Arab Emirates and the Socialist |
| treaty.bd-bt.2017.original.en | bd-bt | treaty |  | pdf | ok | en_article | 137 | Agreement between Bangladesh and Bhutan for avoidance of dou |
| treaty.bd-bt.2020.sro56.bn | bd-bt | treaty |  | pdf | ok | page | 1 | এস. আর. ও, নং ৫৬-আইন/আয়কর/২০২০ |
| treaty.bd-mv.2021.original.en | bd-mv | treaty |  | pdf | ok | en_article | 134 | Agreement between Bangladesh and Maldives for the Eliminatio |
| treaty.bd-np.2019.ird.ne | bd-np | treaty |  | pdf | ok | page | 26 | नेपाल सरकार तथा बङ्गलादेश सरकारबीच दोहोरो कराधान सम्झौता |
| treaty.bd-np.2019.original.en | bd-np | treaty |  | pdf | ok | en_article | 129 | Agreement between Nepal and Bangladesh for the avoidance of  |
| treaty.bd-om.2008.air.bn | bd-om | treaty |  | pdf | ok | page | 7 | Bangladesh Oman air transport agreement as reproduced in Ban |
| treaty.bd-om.nbr.annual-report.2021-22.bn | bd-om | treaty |  | pdf | ok | page | 251 | Bangladesh NBR Annual Report 2021-22: Oman agreement directo |
| treaty.bd-sa.2011.en | bd-sa | treaty |  | pdf | ok | en_article | 118 | Convention between the Government of the Kingdom of Saudi Ar |
| treaty.bd-sg.1980.en | bd-sg | treaty |  | pdf | ok | en_article | 111 | Agreement between the Government of the Republic of Singapor |
| treaty.bh-jo.2000.original.ar | bh-jo | treaty |  | html | ok | html_section | 7 | اتفاقية تجنب الازدواج الضريبي بين البحرين والأردن 2000 |
| treaty.bh-jo.2000.translation.en | bh-jo | treaty |  | docx | ok | whole | 1 | Bahrain–Jordan tax convention, Bahrain legal commission Engl |
| treaty.bh-lb.2003.original.ar | bh-lb | treaty |  | html | ok | whole | 1 | اتفاقية بين حكومة مملكة البحرين وحكومة الجمهورية اللبنانية ل |
| treaty.bh-lb.2003.original.en | bh-lb | treaty |  | docx | ok | whole | 1 | Convention between the Government of the Kingdom of Bahrain  |
| treaty.bh-om.2025.ar | bh-om | treaty |  | pdf | ok | page | 24 | مرسوم سلطاني رقم ٦٢ / ٢٠٢٥ بالتصديق على اتفاقية ضريبية بين ع |
| treaty.bh-pk.2005.en | bh-pk | treaty |  | pdf | ok | en_article | 121 | Convention between Bahrain and Pakistan for the Avoidance of |
| treaty.bh-pk.2019.protocol.en | bh-pk | treaty |  | pdf | ok | en_article | 139 | Protocol amending the Convention between Pakistan and Bahrai |
| treaty.bh-sa.2025.ar | bh-sa | treaty |  | pdf | ok | page | 165 | اتفاقية بين حكومة مملكة البحرين وحكومة المملكة العربية السعو |
| treaty.bt-in.2013.original.en | bt-in | treaty |  | pdf | ok | en_article | 120 | Agreement between India and Bhutan for avoidance of double t |
| treaty.bt-sg.2026.gmc-order.en | bt-sg | treaty |  | pdf | ok | en_article | 139 | Income Tax (Kingdom of Bhutan-Republic of Singapore) (Avoida |
| treaty.bt-sg.2026.original.en | bt-sg | treaty |  | pdf | ok | en_article | 139 | Agreement between Singapore and Bhutan for elimination of do |
| treaty.cn-hk.2006.p2.zh | cn-hk | treaty |  | pdf | ok | cn_article | 6 | 内地和香港特别行政区关于对所得避免双重征税和防止偷漏税的安排第二议定书 |
| treaty.cn-hk.2006.p3.zh | cn-hk | treaty |  | pdf | ok | page | 3 | 《内地和香港特别行政区关于对所得避免双重征税和防止偷漏税的安排》第三议定书 |
| treaty.cn-hk.2006.p4.zh | cn-hk | treaty |  | pdf | ok | cn_article | 6 | 《内地和香港特别行政区关于对所得避免双重征税和防止偷漏税的安排》第四议定书 |
| treaty.cn-hk.2006.p5.zh | cn-hk | treaty |  | pdf | ok | cn_article | 14 | 《内地和香港特别行政区关于对所得避免双重征税和防止偷漏税的安排》第五议定书 |
| treaty.cn-hk.2006.zh | cn-hk | treaty |  | pdf | ok | cn_article | 116 | 内地和香港特别行政区关于对所得避免双重征税和防止偷漏税的安排（含第一议定书） |
| treaty.cn-id.2001.en | cn-id | treaty |  | pdf | ok | en_article | 115 | Agreement between China and Indonesia for the Avoidance of D |
| treaty.cn-id.2001.mli.en | cn-id | treaty |  | pdf | ok | en_article | 120 | Synthesised text of the MLI and the China-Indonesia DTA |
| treaty.cn-id.2001.mou.en | cn-id | treaty |  | pdf | ok | page | 1 | Memorandum of Understanding on the Agreement between China a |
| treaty.cn-id.2001.p1.en | cn-id | treaty |  | pdf | ok | page | 1 | Protocol to the Agreement between China and Indonesia |
| treaty.cn-il.1995.en | cn-il | treaty |  | pdf | ok | en_article | 117 | China–Israel Agreement for the Avoidance of Double Taxation, |
| treaty.cn-il.1995.mli.en | cn-il | treaty |  | pdf | ok | en_article | 125 | Synthesised text of the MLI and the China–Israel tax agreeme |
| treaty.cn-il.1995.protocol.en | cn-il | treaty |  | pdf | ok | en_article | 122 | China–Israel 1995 tax agreement and integral protocol |
| treaty.cn-in.1994.en | cn-in | treaty |  | pdf | ok | en_article | 121 | Agreement between China and India for the Avoidance of Doubl |
| treaty.cn-in.1994.p1.en | cn-in | treaty |  | pdf | ok | page | 1 | Protocol to the Agreement between China and India |
| treaty.cn-in.1994.p2.en | cn-in | treaty |  | pdf | ok | en_article | 35 | Protocol amending the Agreement between China and India (201 |
| treaty.cn-jp.1983.en | cn-jp | treaty |  | pdf | ok | en_article | 114 | Agreement between China and Japan for the Avoidance of Doubl |
| treaty.cn-jp.1983.mli.en | cn-jp | treaty |  | pdf | ok | en_article | 117 | Synthesised text of the MLI and the China-Japan DTA |
| treaty.cn-jp.1983.notes.en | cn-jp | treaty |  | pdf | ok | page | 6 | Exchange of Notes (China-Japan) |
| treaty.cn-jp.1983.p1.en | cn-jp | treaty |  | pdf | ok | page | 1 | Protocol to the Agreement between China and Japan |
| treaty.cn-kr.1994.en | cn-kr | treaty |  | pdf | ok | en_article | 114 | Agreement between China and Korea for the Avoidance of Doubl |
| treaty.cn-kr.1994.mli.en | cn-kr | treaty |  | pdf | ok | en_article | 128 | Synthesised text of the MLI and the China-Korea DTA |
| treaty.cn-kr.1994.mou1.en | cn-kr | treaty |  | pdf | ok | page | 2 | Memorandum of Understanding on the Tax Agreement between Chi |
| treaty.cn-kr.1994.mou2.en | cn-kr | treaty |  | pdf | ok | page | 3 | Memorandum of Understanding on the Agreement between China a |
| treaty.cn-kr.1994.p1.en | cn-kr | treaty |  | pdf | ok | page | 1 | Protocol to the Agreement between China and Korea |
| treaty.cn-kr.1994.p2.en | cn-kr | treaty |  | pdf | ok | en_article | 9 | Second Protocol to the Agreement between China and Korea |
| treaty.cn-kw.1989.en | cn-kw | treaty |  | pdf | ok | en_article | 126 | China and Kuwait income and capital tax agreement |
| treaty.cn-my.1985.en | cn-my | treaty |  | pdf | ok | en_article | 125 | Agreement between China and Malaysia for the Avoidance of Do |
| treaty.cn-my.1985.mli.en | cn-my | treaty |  | pdf | ok | en_article | 126 | Synthesised text of the MLI and the China-Malaysia DTA |
| treaty.cn-my.1985.notes.en | cn-my | treaty |  | pdf | ok | page | 4 | Exchange of Notes (China-Malaysia) |
| treaty.cn-my.1985.p1.en | cn-my | treaty |  | pdf | ok | page | 2 | Protocol (China-Malaysia) |
| treaty.cn-np.2001.original.en | cn-np | treaty |  | pdf | ok | en_article | 119 | Agreement between the Government of Nepal and the Government |
| treaty.cn-np.2001.original.zh | cn-np | treaty |  | html | ok | cn_article | 119 | 中华人民共和国政府和尼泊尔王国政府关于对所得避免双重征税和防止偷漏税的协定 |
| treaty.cn-om.2002.mli.zh | cn-om | treaty |  | pdf | ok | cn_article | 122 | 中国阿曼税收协定与多边公约整合文本 |
| treaty.cn-om.2002.zh | cn-om | treaty |  | pdf | ok | cn_article | 116 | 中华人民共和国和阿曼关于对所得避免双重征税的协定 |
| treaty.cn-pk.fbr.en | cn-pk | treaty |  | pdf | ok | en_article | 139 | Pakistan–China income tax agreement |
| treaty.cn-sa.2006.en | cn-sa | treaty |  | pdf | ok | en_article | 121 | China Saudi Arabia income and capital tax agreement and prot |
| treaty.cn-sa.2006.mli.zh | cn-sa | treaty |  | pdf | ok | cn_article | 122 | 中沙税收协定与多边公约整合文本 |
| treaty.cn-sg.2007.en | cn-sg | treaty |  | pdf | ok | en_article | 122 | Agreement between China and Singapore for the Avoidance of D |
| treaty.cn-sg.2007.mli.en | cn-sg | treaty |  | pdf | ok | en_article | 132 | Synthesised text of the MLI and the China-Singapore DTA |
| treaty.cn-sg.2007.p2.en | cn-sg | treaty |  | pdf | ok | en_article | 6 | Second Protocol to the Agreement between China and Singapore |
| treaty.cn-sg.2007.p3.en | cn-sg | treaty |  | pdf | ok | page | 2 | Third Protocol to the Agreement between China and Singapore |
| treaty.cn-th.1986.en | cn-th | treaty |  | pdf | ok | en_article | 116 | Agreement between China and Thailand for the Avoidance of Do |
| treaty.cn-th.1986.mli.en | cn-th | treaty |  | pdf | ok | en_article | 117 | Synthesised text of the MLI and the China-Thailand DTA |
| treaty.cn-vn.1995.en | cn-vn | treaty |  | pdf | ok | en_article | 116 | Agreement between China and Viet Nam for the Avoidance of Do |
| treaty.cn-vn.1995.mli.en | cn-vn | treaty |  | pdf | ok | en_article | 120 | Synthesised text of the MLI and the China-Vietnam DTA |
| treaty.cn-vn.1995.notes.en | cn-vn | treaty |  | pdf | ok | page | 2 | Exchange of Notes (China-Viet Nam) |
| treaty.cn-vn.1995.p1.en | cn-vn | treaty |  | pdf | ok | page | 1 | Protocol to the Agreement between China and Viet Nam |
| treaty.hk-id.2010.en | hk-id | treaty |  | rtf | ok | en_article | 133 | Hong Kong-Indonesia comprehensive DTA, s.49 Order (Cap. 112B |
| treaty.hk-id.2010.mli.en | hk-id | treaty |  | pdf | ok | en_article | 134 | Synthesised text of the MLI and the Hong Kong-Indonesia DTA  |
| treaty.hk-in.2018.en | hk-in | treaty |  | rtf | ok | en_article | 144 | Hong Kong-India comprehensive DTA, s.49 Order (Cap. 112DD) |
| treaty.hk-in.2018.mli.en | hk-in | treaty |  | pdf | ok | en_article | 144 | Synthesised text of the MLI and the Hong Kong-India DTA (IRD |
| treaty.hk-jo.2004.air-article.en | hk-jo | treaty |  | pdf | ok | page | 3 | Agreement concerning Air Services, Article 9: Avoidance of D |
| treaty.hk-jo.2025.original.en | hk-jo | treaty |  | pdf | ok | en_article | 125 | Agreement between Hong Kong SAR and Jordan for the eliminati |
| treaty.hk-jp.2010.en | hk-jp | treaty |  | rtf | ok | en_article | 135 | Hong Kong-Japan comprehensive DTA, s.49 Order (Cap. 112BS) |
| treaty.hk-jp.2010.mli.en | hk-jp | treaty |  | pdf | ok | en_article | 132 | Synthesised text of the MLI and the Hong Kong-Japan DTA (IRD |
| treaty.hk-jp.2010.notes.en | hk-jp | treaty |  | pdf | ok | page | 3 | Exchange of Notes of 31 March 2012 regarding Article 11 of t |
| treaty.hk-kr.2014.en | hk-kr | treaty |  | rtf | ok | en_article | 123 | Hong Kong-Korea comprehensive DTA, s.49 Order (Cap. 112CL) |
| treaty.hk-kr.2014.mli.en | hk-kr | treaty |  | pdf | ok | en_article | 121 | Synthesised text of the MLI and the Hong Kong-Korea DTA (IRD |
| treaty.hk-kw.2010.en | hk-kw | treaty |  | pdf | ok | en_article | 128 | Hong Kong and Kuwait income tax agreement, reproduced in Leg |
| treaty.hk-mv.2025.original.en | hk-mv | treaty |  | pdf | ok | en_article | 128 | Agreement between the Government of the Hong Kong Special Ad |
| treaty.hk-my.2012.en | hk-my | treaty |  | rtf | ok | en_article | 133 | Hong Kong-Malaysia comprehensive DTA, s.49 Order (Cap. 112CC |
| treaty.hk-my.2012.mli.en | hk-my | treaty |  | pdf | ok | en_article | 132 | Synthesised text of the MLI and the Hong Kong-Malaysia DTA ( |
| treaty.hk-om.hkird.concluded-list.en | hk-om | treaty |  | html | ok | whole | 1 | Hong Kong IRD concluded comprehensive double taxation agreem |
| treaty.hk-om.hkird.negotiations.en | hk-om | treaty |  | html | ok | alias of il.ird.hk-tax-agreement-negotiations.en | 0 | Hong Kong IRD tax treaty negotiation schedule including Oman |
| treaty.hk-pk.fbr.en | hk-pk | treaty |  | pdf | ok | en_article | 39 | Pakistan–Hong Kong income tax agreement |
| treaty.hk-sa.2017.en | hk-sa | treaty |  | pdf | ok | en_article | 114 | Hong Kong Saudi Arabia tax agreement and protocol 2017 |
| treaty.hk-sa.2017.mli.en | hk-sa | treaty |  | pdf | ok | en_article | 116 | Hong Kong Saudi Arabia agreement and MLI synthesised text |
| treaty.hk-th.2005.en | hk-th | treaty |  | rtf | ok | en_article | 124 | Hong Kong-Thailand comprehensive DTA, s.49 Order (Cap. 112AX |
| treaty.hk-th.2005.mli.en | hk-th | treaty |  | pdf | ok | en_article | 124 | Synthesised text of the MLI and the Hong Kong-Thailand DTA ( |
| treaty.hk-th.2005.notes.en | hk-th | treaty |  | pdf | ok | page | 1 | Note from the Government of Hong Kong to the Government of T |
| treaty.hk-vn.2008.en | hk-vn | treaty |  | rtf | ok | en_article | 128 | Hong Kong-Viet Nam comprehensive DTA and its 2014 Protocol,  |
| treaty.id-in.2012.mli.en | id-in | treaty |  | pdf | ok | en_article | 156 | Synthesised text of the Indonesia–India Double Taxation Agre |
| treaty.id-jo.1996.original.id | id-jo | treaty |  | pdf | ok | page | 22 | Persetujuan penghindaran pajak berganda Indonesia–Yordania d |
| treaty.id-jp.1982.mli.en | id-jp | treaty |  | pdf | ok | en_article | 126 | Synthesised text of the Indonesia–Japan Double Taxation Agre |
| treaty.id-kr.1988.mli.en | id-kr | treaty |  | pdf | ok | en_article | 35 | Synthesised text of the Indonesia–Republic of Korea Double T |
| treaty.id-my.1991.mli.en | id-my | treaty |  | pdf | ok | en_article | 140 | Synthesised text of the Indonesia–Malaysia Double Taxation A |
| treaty.id-om.indonesia-tax-annual-report.2018.id | id-om | treaty |  | pdf | ok | page | 250 | Indonesia tax authority annual report 2018 including Oman tr |
| treaty.id-om.indonesia-tax-treaty-directory.en | id-om | treaty |  | html | ok | whole | 1 | Indonesia Directorate General of Taxes tax treaty list |
| treaty.id-om.indonesia-treaty-list.p1.en | id-om | treaty |  | json | ok | whole | 1 | Indonesia official treaty dataset first page |
| treaty.id-om.indonesia-treaty-list.p2.en | id-om | treaty |  | json | ok | whole | 1 | Indonesia official treaty dataset second page |
| treaty.id-om.indonesia-treaty-search.en | id-om | treaty |  | json | ok | whole | 1 | Indonesia tax treaty official dataset search for Oman |
| treaty.id-pk.fbr.en | id-pk | treaty |  | pdf | ok | en_article | 129 | Pakistan–Indonesia income tax agreement |
| treaty.id-sa.1991.air.en | id-sa | treaty |  | pdf | ok | en_article | 38 | Indonesia Saudi Arabia air transport tax exemption agreement |
| treaty.id-sg.2020.en | id-sg | treaty |  | html | ok | en_article | 34 | Indonesia–Singapore Agreement for the Elimination of Double  |
| treaty.id-th.2012.mli.en | id-th | treaty |  | html | ok | en_article | 41 | Synthesised text of the Indonesia–Thailand Double Taxation A |
| treaty.id-vn.1997.mli.en | id-vn | treaty |  | pdf | ok | en_article | 128 | Synthesised text of the Indonesia–Vietnam Double Taxation Ag |
| treaty.il-jp.1993.mli.en | il-jp | treaty |  | pdf | ok | en_article | 125 | Synthesised text of the MLI and the Japan–Israel tax convent |
| treaty.il-jp.1993.original.en | il-jp | treaty |  | pdf | scanned_or_empty | page | 0 | Convention between Japan and Israel for the Avoidance of Dou |
| treaty.il-sg.2005.mli.en | il-sg | treaty |  | pdf | ok | en_article | 240 | Agreement between Israel and Singapore for the Avoidance of  |
| treaty.il-th.1996.original.part1.en | il-th | treaty |  | html | ok | en_article | 21 | Thailand Israel income tax treaty official website articles  |
| treaty.il-th.1996.original.part2.en | il-th | treaty |  | html | ok | en_article | 25 | Thailand Israel income tax treaty official website articles  |
| treaty.il-th.1996.original.part3.en | il-th | treaty |  | html | ok | en_article | 28 | Thailand Israel income tax treaty official website articles  |
| treaty.il-th.1996.original.part4.en | il-th | treaty |  | html | ok | en_article | 12 | Thailand Israel income tax treaty official website articles  |
| treaty.il-th.1996.original.part5.en | il-th | treaty |  | html | ok | en_article | 20 | Thailand Israel income tax treaty official website articles  |
| treaty.il-th.1996.original.part6.en | il-th | treaty |  | html | ok | en_article | 18 | Thailand Israel income tax treaty official website articles  |
| treaty.il-th.1996.ratification.en | il-th | treaty |  | pdf | scanned_or_empty | page | 0 | Thailand Israel 1996 signed income tax convention, integral  |
| treaty.il-vn.2009.original.en | il-vn | treaty |  | pdf | scanned_or_empty | page | 0 | Agreement between Vietnam and Israel for the Avoidance of Do |
| treaty.in-jp.1989.en | in-jp | treaty |  | pdf | ocr | en_article | 192 | Convention between the Government of Japan and the Governmen |
| treaty.in-jp.1989.mli.en | in-jp | treaty |  | pdf | ok | en_article | 134 | Synthesised Text of the MLI and the Convention between Japan |
| treaty.in-jp.2006.protocol.en | in-jp | treaty |  | pdf | ok | page | 3 | Protocol Amending the Convention between Japan and India for |
| treaty.in-jp.2015.protocol.en | in-jp | treaty |  | pdf | ok | en_article | 22 | Protocol Amending the Convention between Japan and India for |
| treaty.in-kr.2015.law | in-kr | treaty |  | html | ok | whole | 1 | Agreement between the Republic of Korea and the Republic of  |
| treaty.in-kw.2017.protocol.en | in-kw | treaty |  | pdf | ocr | en_article | 9 | 2017 Protocol amending the India–Kuwait income tax agreement |
| treaty.in-mv.2016.air.en | in-mv | treaty |  | pdf | ok | en_article | 21 | Agreement between India and Maldives for Avoidance of Double |
| treaty.in-my.2012.hasil | in-my | treaty |  | pdf | ok | en_article | 147 | Double Taxation Avoidance Agreement between Malaysia and the |
| treaty.in-my.2012.mli.hasil | in-my | treaty |  | pdf | ok | en_article | 155 | Synthesised Text: Malaysia-India Double Taxation Avoidance A |
| treaty.in-np.2011.original.en | in-np | treaty |  | pdf | ok | en_article | 138 | Agreement between the Government of Nepal and the Government |
| treaty.in-om.2025.protocol.en | in-om | treaty |  | pdf | ok | en_article | 43 | India Oman protocol amending the double taxation agreement |
| treaty.in-om.oecd.treaty-shopping.2024.en | in-om | treaty |  | pdf | ok | page | 324 | OECD 2024 treaty shopping peer review |
| treaty.in-om.original.en | in-om | treaty |  | pdf | ok | en_article | 123 | India Oman double taxation agreement |
| treaty.in-sa.2006.en | in-sa | treaty |  | pdf | ok | en_article | 136 | India Saudi Arabia tax convention and protocol |
| treaty.in-sg.1994.en | in-sg | treaty |  | pdf | ok | en_article | 241 | Agreement between the Government of the Republic of Singapor |
| treaty.in-th.2015.en | in-th | treaty |  | pdf | ocr | en_article | 122 | Convention between the Kingdom of Thailand and the Republic  |
| treaty.in-th.2015.protocol.en | in-th | treaty |  | pdf | ocr | page | 1 | Protocol to the Convention between the Kingdom of Thailand a |
| treaty.in-vn.1994.mofa | in-vn | treaty |  | html | ok | whole | 1 | Agreement between Viet Nam and India for the Avoidance of Do |
| treaty.in-vn.1994.mofa.text | in-vn | treaty |  | pdf | ocr | en_article | 130 | Agreement between Viet Nam and India for the Avoidance of Do |
| treaty.iq-om.2025.original.ar | iq-om | treaty |  | pdf | ok | page | 40 | اتفاقية بين حكومة سلطنة عمان وحكومة جمهورية العراق لتجنب الا |
| treaty.iq-sa.2021.original.ar | iq-sa | treaty |  | html | ok | html_section | 33 | اتفاقية بين حكومة المملكة العربية السعودية وحكومة جمهورية ال |
| treaty.jo-kr.2004.nts.original.en-ko | jo-kr | treaty |  | json | ok | whole | 1 | Korea National Tax Service bilingual text of the Korea–Jorda |
| treaty.jo-kr.2004.original.en | jo-kr | treaty |  | pdf | ocr | en_article | 121 | Convention between the Republic of Korea and Jordan for the  |
| treaty.jo-lb.2002.original.ar | jo-lb | treaty |  | pdf | scanned_or_empty | page | 0 | اتفاقية بين حكومة الجمهورية اللبنانية وحكومة المملكة الأردني |
| treaty.jo-my.1994.mli.en | jo-my | treaty |  | pdf | ok | en_article | 118 | Synthesised text of the MLI and the Malaysia Jordan tax agre |
| treaty.jo-my.1994.original.en | jo-my | treaty |  | pdf | ok | en_article | 114 | Malaysia Government Gazette P.U. (A) 190/1999 and Malaysia J |
| treaty.jo-pk.2006.mli.en | jo-pk | treaty |  | pdf | ok | en_article | 123 | Jordan–Pakistan 2006 tax convention as synthesised with the  |
| treaty.jo-pk.2006.original.en | jo-pk | treaty |  | pdf | ok | en_article | 121 | Convention between Jordan and Pakistan for the Avoidance of  |
| treaty.jo-qa.2004.original.ar | jo-qa | treaty |  | pdf | ok | page | 16 | اتفاقية تجنب الازدواج الضريبي بين حكومة دولة قطر وحكومة المم |
| treaty.jo-sa.2016.original.ar | jo-sa | treaty |  | pdf | ok | page | 30 | اتفاقية بين حكومة المملكة العربية السعودية وحكومة المملكة ال |
| treaty.jo-sa.2016.protocol.ar | jo-sa | treaty |  | pdf | ok | alias of treaty.jo-sa.2016.original.ar | 0 | بروتوكول الاتفاقية بين المملكة العربية السعودية والمملكة الأ |
| treaty.jo-sg.2021.original.en | jo-sg | treaty |  | pdf | ok | en_article | 121 | Agreement between Singapore and Jordan for the elimination o |
| treaty.jo-sg.2021.protocol.en | jo-sg | treaty |  | pdf | ok | alias of treaty.jo-sg.2021.original.en | 0 | Protocol to the 2021 Singapore–Jordan tax agreement |
| treaty.jp-kr.1998.mli.en | jp-kr | treaty |  | pdf | ok | en_article | 128 | Synthesised text of the MLI and the Japan-Korea convention |
| treaty.jp-kw.2010.en | jp-kw | treaty |  | pdf | ok | en_article | 131 | Japan and Kuwait income tax convention and protocol |
| treaty.jp-my.1999.mli.en | jp-my | treaty |  | pdf | ok | en_article | 126 | Synthesised text of the MLI and the Japan-Malaysia agreement |
| treaty.jp-om.2014.en | jp-om | treaty |  | pdf | ok | en_article | 128 | Agreement between Japan and Oman for the avoidance of double |
| treaty.jp-om.2014.mli.en | jp-om | treaty |  | pdf | ok | en_article | 127 | Synthesised text of the MLI and Japan–Oman agreement |
| treaty.jp-om.mof.mli-application.en | jp-om | treaty |  | html | ok | whole | 1 | Japan MOF summary of MLI application to the Oman tax treaty |
| treaty.jp-pk.fbr.en | jp-pk | treaty |  | pdf | ok | en_article | 130 | Pakistan–Japan income tax agreement |
| treaty.jp-sa.2010.en | jp-sa | treaty |  | pdf | ok | en_article | 134 | Japan Saudi Arabia income tax convention and protocol 2010 |
| treaty.jp-sa.2010.mli.en | jp-sa | treaty |  | pdf | ok | en_article | 134 | Japan Saudi Arabia convention and MLI synthesised text |
| treaty.jp-sa.2013.notes.ja | jp-sa | treaty |  | pdf | ok | page | 5 | Japan Saudi Arabia 2013 exchange of notes |
| treaty.jp-sg.1994.mli.en | jp-sg | treaty |  | pdf | ok | en_article | 134 | Synthesised text of the MLI and the Japan-Singapore agreemen |
| treaty.jp-sg.1994.p1.en | jp-sg | treaty |  | pdf | ok | page | 3 | Protocol amending the Japan-Singapore agreement (2010) |
| treaty.jp-th.1990.mli.en | jp-th | treaty |  | pdf | ok | en_article | 124 | Synthesised text of the MLI and the Japan-Thailand conventio |
| treaty.jp-vn.1995.mli.en | jp-vn | treaty |  | pdf | ok | en_article | 128 | Synthesised text of the MLI and the Japan-Viet Nam agreement |
| treaty.jp-vn.1995.notes.en | jp-vn | treaty |  | pdf | ok | page | 5 | Japan-Viet Nam exchange of notes (2014), Japanese and Englis |
| treaty.kr-kw.1998.en | kr-kw | treaty |  | pdf | ok | page | 18 | Korea and Kuwait income and capital tax convention and same- |
| treaty.kr-kw.2007.protocol.en | kr-kw | treaty |  | pdf | ocr | en_article | 13 | 2007 amending protocol to the Korea–Kuwait income and capita |
| treaty.kr-my.1982.hasil | kr-my | treaty |  | pdf | ok | en_article | 126 | Double Taxation Avoidance Agreement between Malaysia and the |
| treaty.kr-my.1982.mli.hasil | kr-my | treaty |  | pdf | ok | en_article | 127 | Synthesised Text: Malaysia-Korea Double Taxation Avoidance A |
| treaty.kr-np.2001.original.en | kr-np | treaty |  | pdf | ok | en_article | 121 | Agreement between the Government of Nepal and the Republic o |
| treaty.kr-om.2005.nts-api.en | kr-om | treaty |  | json | ok | whole | 1 | Korea Oman agreement and protocol from Korea NTS treaty inte |
| treaty.kr-om.original.en | kr-om | treaty |  | pdf | ok | en_article | 119 | Korea Oman double taxation agreement text with unfilled exec |
| treaty.kr-pk.fbr.en | kr-pk | treaty |  | pdf | ok | en_article | 120 | Pakistan–Korea income tax agreement |
| treaty.kr-sa.2007.en | kr-sa | treaty |  | pdf | ok | en_article | 126 | Korea Saudi Arabia income tax convention and protocol |
| treaty.kr-sg.2019.iras | kr-sg | treaty |  | pdf | ok | en_article | 248 | Agreement between Singapore and the Republic of Korea for th |
| treaty.kr-th.2006.rd | kr-th | treaty |  | pdf | ocr | en_article | 129 | Convention between Thailand and the Republic of Korea for th |
| treaty.kr-vn.1994.mofa | kr-vn | treaty |  | html | ok | whole | 1 | Agreement between Viet Nam and the Republic of Korea for the |
| treaty.kr-vn.1994.mofa.text | kr-vn | treaty |  | pdf | ocr | en_article | 121 | Agreement between Viet Nam and the Republic of Korea for the |
| treaty.kr-vn.2019.protocol.mofa | kr-vn | treaty |  | html | ok | whole | 1 | Second Protocol amending the Viet Nam-Korea Double Taxation  |
| treaty.kr-vn.2019.protocol.mofa.text | kr-vn | treaty |  | pdf | ocr | page | 42 | Second Protocol amending the Viet Nam-Korea Double Taxation  |
| treaty.kw-lb.2001.original.ar | kw-lb | treaty |  | pdf | scanned_or_empty | page | 0 | اتفاقية بين الجمهورية اللبنانية ودولة الكويت لتجنب الازدواج  |
| treaty.kw-my.2010.protocol.en | kw-my | treaty |  | pdf | ok | page | 3 | 2010 protocol amending the Malaysia–Kuwait income tax agreem |
| treaty.kw-pk.fbr.en | kw-pk | treaty |  | pdf | ok | en_article | 117 | Pakistan–Kuwait income tax agreement |
| treaty.kw-sa.2024.ar | kw-sa | treaty |  | pdf | ok | page | 33 | Agreement between Saudi Arabia and Kuwait for the avoidance  |
| treaty.kw-sg.2002.en | kw-sg | treaty |  | pdf | ok | en_article | 122 | Singapore and Kuwait income tax agreement and protocol |
| treaty.kw-th.2003.en | kw-th | treaty |  | pdf | ocr | en_article | 120 | Income tax agreement between Thailand and Kuwait, signed 29  |
| treaty.kw-th.2003.protocol.en | kw-th | treaty |  | pdf | ocr | page | 2 | Protocol integral to the 2003 Thailand–Kuwait income tax agr |
| treaty.kw-th.2003.signing-record.en | kw-th | treaty |  | pdf | ocr | page | 2 | Kuwait Embassy Note No. 190/2003 and full powers for the 200 |
| treaty.kw-vn.2009.en | kw-vn | treaty |  | pdf | ocr | en_article | 129 | Vietnam–Kuwait agreement to avoid double taxation, 10 March  |
| treaty.lb-my.2003.original.en | lb-my | treaty |  | pdf | ok | en_article | 237 | Agreement between the Government of Malaysia and the Governm |
| treaty.lb-om.2001.original.ar | lb-om | treaty |  | pdf | ok | page | 22 | اتفاقية بين حكومة سلطنة عمان وحكومة الجمهورية اللبنانية لتجن |
| treaty.lb-pk.2005.original.en | lb-pk | treaty |  | pdf | ok | en_article | 121 | Convention Between the Lebanese Republic and the Islamic Rep |
| treaty.lb-qa.2005.original.ar | lb-qa | treaty |  | json | ok | whole | 1 | اتفاقية بين حكومة دولة قطر وحكومة الجمهورية اللبنانية بشأن ت |
| treaty.mv-my.2023.original.en | mv-my | treaty |  | pdf | ok | en_article | 120 | Agreement between Maldives and Malaysia for the Elimination  |
| treaty.my-om.hasil.annual-report.2000.en | my-om | treaty |  | pdf | ok | page | 56 | Malaysia Inland Revenue Board Annual Report 2000: Oman DTA s |
| treaty.my-om.hasil.annual-report.2012.en | my-om | treaty |  | pdf | ok | page | 110 | Malaysia Inland Revenue Board Annual Report 2012: Oman DTA s |
| treaty.my-om.hasil.comprehensive-list.2026 | my-om | treaty |  | html | ok | whole | 1 | Malaysia Inland Revenue comprehensive double taxation agreem |
| treaty.my-om.hasil.limited-list.2026 | my-om | treaty |  | html | ok | whole | 1 | Malaysia Inland Revenue limited double taxation agreement di |
| treaty.my-pk.fbr.en | my-pk | treaty |  | pdf | ok | en_article | 127 | Pakistan–Malaysia income tax agreement |
| treaty.my-sa.1993.air.en | my-sa | treaty |  | pdf | ok | en_article | 18 | Malaysia–Saudi Arabia 1993 air transport income tax agreemen |
| treaty.my-sa.2006.en | my-sa | treaty |  | pdf | ok | en_article | 116 | Malaysia Saudi Arabia tax treaty official English text |
| treaty.my-sa.2006.mli.en | my-sa | treaty |  | pdf | ok | en_article | 115 | Malaysia Saudi Arabia tax treaty MLI synthesised text |
| treaty.my-sg.2004.en | my-sg | treaty | 1;2;3;4 | pdf | ok | en_article | 130 | Agreement between the Government of Malaysia and the Governm |
| treaty.my-th.1982.en | my-th | treaty | 1;2;3;4 | pdf | ok | en_article | 136 | Agreement between the Government of Malaysia and the Governm |
| treaty.my-vn.1995.en | my-vn | treaty | 1;2;3;4 | pdf | ok | en_article | 123 | Agreement between the Government of Malaysia and the Governm |
| treaty.np-pk.2001.fbr.en | np-pk | treaty |  | pdf | ok | en_article | 125 | Agreement between Pakistan and Nepal for the avoidance of do |
| treaty.np-qa.2007.original.en | np-qa | treaty |  | pdf | ok | en_article | 76 | Agreement between the Government of the State of Qatar and t |
| treaty.np-th.1998.ird.en | np-th | treaty |  | pdf | ok | en_article | 114 | Agreement between the Government of Nepal and the Government |
| treaty.np-th.1998.notifications.en | np-th | treaty |  | pdf | ocr | page | 2 | Exchange of notifications on entry into force of the Nepal–T |
| treaty.np-th.1998.original.en | np-th | treaty |  | pdf | ocr | en_article | 114 | Agreement between the Government of the Kingdom of Thailand  |
| treaty.np-th.1998.protocol.en | np-th | treaty |  | pdf | ocr | page | 1 | Protocol to the Agreement between the Government of the King |
| treaty.om-pk.1999.en | om-pk | treaty |  | pdf | ok | en_article | 124 | Agreement between Pakistan and Oman for the avoidance of dou |
| treaty.om-pk.1999.mli.en | om-pk | treaty |  | pdf | ok | en_article | 128 | Synthesised text of the MLI and Pakistan–Oman tax agreement |
| treaty.om-qa.2021.original.ar | om-qa | treaty |  | pdf | ok | page | 35 | Oman Qatar double taxation agreement |
| treaty.om-qa.2022.qatar-ratification.record.ar | om-qa | treaty |  | json | ok | whole | 1 | Qatar Decree 45/2022 ratifying Oman income and capital tax a |
| treaty.om-sg.2003.en | om-sg | treaty |  | pdf | ok | en_article | 134 | Agreement between Singapore and Oman for the avoidance of do |
| treaty.om-th.2003.en | om-th | treaty |  | pdf | ok | en_article | 124 | Agreement between Thailand and Oman for the avoidance of dou |
| treaty.om-th.2003.web1.en | om-th | treaty |  | html | ok | en_article | 20 | Oman Thailand agreement Articles 1–5 |
| treaty.om-th.2003.web2.en | om-th | treaty |  | html | ok | en_article | 30 | Oman Thailand agreement Articles 6–10 |
| treaty.om-th.2003.web3.en | om-th | treaty |  | html | ok | en_article | 31 | Oman Thailand agreement Articles 11–15 |
| treaty.om-th.2003.web4.en | om-th | treaty |  | html | ok | en_article | 13 | Oman Thailand agreement Articles 16–20 |
| treaty.om-th.2003.web5.en | om-th | treaty |  | html | ok | en_article | 22 | Oman Thailand agreement Articles 21–25 |
| treaty.om-th.2003.web6.en | om-th | treaty |  | html | ok | en_article | 12 | Oman Thailand agreement Articles 26–29 and protocol |
| treaty.om-vn.2008.en | om-vn | treaty |  | pdf | ok | en_article | 139 | Agreement between Oman and Vietnam for the avoidance of doub |
| treaty.om-vn.2008.mofa-entry-confirmation.vi | om-vn | page | 11 | pdf | ocr | page | 1 | Vietnam MOFA confirmation 57/2009/SL-LPQT of Oman treaty ent |
| treaty.om-vn.vietnam-mofa-index.en | om-vn | treaty |  | html | ok | whole | 1 | Vietnam Ministry of Foreign Affairs treaty database search p |
| treaty.pk-qa.fbr.en | pk-qa | treaty |  | pdf | ok | en_article | 113 | Pakistan–Qatar income tax agreement |
| treaty.pk-sa.fbr.en | pk-sa | treaty |  | pdf | ok | en_article | 120 | Pakistan–Saudi Arabia income tax agreement |
| treaty.pk-sg.fbr.en | pk-sg | treaty |  | pdf | ok | en_article | 126 | Pakistan–Singapore income tax agreement |
| treaty.pk-th.fbr.en | pk-th | treaty |  | pdf | ok | en_article | 126 | Pakistan–Thailand income tax agreement |
| treaty.pk-vn.fbr.en | pk-vn | treaty |  | pdf | ok | en_article | 124 | Pakistan–Vietnam income tax agreement |
| treaty.sa-sg.1991.air.en | sa-sg | treaty |  | pdf | ok | en_article | 15 | Singapore–Saudi Arabia reciprocal air transport income tax e |
| treaty.sa-sg.2010.en | sa-sg | treaty |  | pdf | ok | en_article | 128 | Singapore Saudi Arabia Income Tax Agreement 2010 and Protoco |
| treaty.sa-th.1994.air.en | sa-th | treaty |  | pdf | ocr | en_article | 20 | Saudi Arabia Thailand limited air transport taxation agreeme |
| treaty.sa-vn.2010.en | sa-vn | treaty |  | pdf | ok | en_article | 119 | Saudi Arabia Vietnam income tax agreement incomplete officia |
| treaty.sa-vn.2010.vi | sa-vn | treaty |  | pdf | ok | page | 37 | Hiệp định tránh đánh thuế hai lần Việt Nam và A-rập Xê-út |
| treaty.sg-th.2015.en | sg-th | treaty |  | pdf | ok | en_article | 235 | Agreement between Singapore and Thailand for the Avoidance o |
| treaty.sg-vn.1994.en | sg-vn | treaty |  | pdf | ok | en_article | 149 | Agreement between Singapore and Vietnam for the Avoidance of |
| treaty.th-vn.1992.art01-05.en | th-vn | treaty |  | html | ok | en_article | 20 | Agreement between Thailand and Viet Nam for the Avoidance of |
| treaty.th-vn.1992.art06-10.en | th-vn | treaty |  | html | ok | en_article | 24 | Agreement between Thailand and Viet Nam for the Avoidance of |
| treaty.th-vn.1992.art11-15.en | th-vn | treaty |  | html | ok | en_article | 27 | Agreement between Thailand and Viet Nam for the Avoidance of |
| treaty.th-vn.1992.art16-20.en | th-vn | treaty |  | html | ok | en_article | 11 | Agreement between Thailand and Viet Nam for the Avoidance of |
| treaty.th-vn.1992.art21-25.en | th-vn | treaty |  | html | ok | en_article | 16 | Agreement between Thailand and Viet Nam for the Avoidance of |
| treaty.th-vn.1992.art26-28.en | th-vn | treaty |  | html | ok | en_article | 5 | Agreement between Thailand and Viet Nam for the Avoidance of |
| vn.btc.tax-administration.14-vbhn-2026 | vn | regulation | 7 | pdf | ocr | vn_article | 355 | Consolidated Circular 80/2021/TT-BTC on Tax Administration ( |
| vn.btc.treaty-procedure | vn | regulation | 7;8 | pdf | ok | page | 94 | Văn bản hợp nhất Thông tư hướng dẫn thực hiện Hiệp định thuế |
| vn.gov.beneficial-owner-criteria | vn | guidance | 5 | htm | ok | html_section | 140 | Nghị định 168/2025/NĐ-CP về đăng ký doanh nghiệp |
| vn.gov.pit-withholding-rates | vn | page | 6;page_rates | htm | ok | html_section | 10 | Quy định mới về khấu trừ thuế thu nhập cá nhân |
| vn.gov.related-party-tax-avoidance | vn | guidance | 4 | htm | ok | html_section | 13 | Tăng cường công tác nghiệp vụ phát hiện, điều tra, xử lý ngh |
| vn.gov.tax-filing-deadlines | vn | page | page_deadlines | htm | ok | html_section | 10 | Quy định thời hạn nộp hồ sơ khai thuế |
| vn.law.cit2025.en | vn | law | 1;4;9 | htm | ok | whole | 1 | Law on Corporate Income Tax |
| vn.law.pit.consolidation103.2025.vi | vn | law | 2 | doc | ok | vn_article | 92 | Luật Thuế thu nhập cá nhân — 103/VBHN-VPQH |
| vn.law.pit.consolidation112.2026.vi | vn | law | 2 | pdf | ocr | page | 15 | Luật Thuế thu nhập cá nhân — 112/VBHN-VPQH |
| vn.law.pit2026.vi | vn | law | 2 | pdf | ok | vn_article | 140 | Luật Thuế thu nhập cá nhân số 109/2025/QH15 |
| vn.mofa.treaty-index | vn | page | page_treaties | html | ok | whole | 1 | Cơ sở dữ liệu Điều ước quốc tế |

## Errors

- doc jo.uk.hmrc.treaty-relief-claim.en: url https://www.gov.uk/hmrc-internal-manuals/double-taxation-relief/dt10862 is not on an official host (fetch.py OFFICIAL); register the official address and say in note where the copy came from
- doc bt.gmc.income-tax-act.2025.en: url https://gmc-image-storage.s3.ap-southeast-1.amazonaws.com/legislatioin/pqz64hdf69sas5jh9juir41z.pdf is not on an official host (fetch.py OFFICIAL); register the official address and say in note where the copy came from
- doc bt.gmc.income-tax-commencement.2026.en: url https://gmc-image-storage.s3.ap-southeast-1.amazonaws.com/legislatioin/sub-items/vwlxf32fqiniteyc2o1m1mbg-1790855117739.pdf is not on an official host (fetch.py OFFICIAL); register the official address and say in note where the copy came from
- doc treaty.bt-sg.2026.gmc-order.en: url https://gmc-image-storage.s3.ap-southeast-1.amazonaws.com/legislatioin/sub-items/o8ev7e9c0kxclm1umj5ybcdp-1797591623140.pdf is not on an official host (fetch.py OFFICIAL); register the official address and say in note where the copy came from
- doc intl.arab-economic-unity.tax-convention.1997.ar: no text (scanned_or_empty)
- doc treaty.il-jp.1993.original.en: no text (scanned_or_empty)
- doc treaty.il-vn.2009.original.en: no text (scanned_or_empty)
- doc treaty.il-th.1996.ratification.en: no text (scanned_or_empty)
- doc treaty.jo-qa.2004.original.ar: Arabic text layer garbled (letters reversed or missing); register the page of uaelegislation.gov.ae or another source whose text copies correctly
- doc lb.pcm.budget-law.40.2026.ar: no text (scanned_or_empty)
- doc treaty.jo-lb.2002.original.ar: no text (scanned_or_empty)
- doc treaty.kw-lb.2001.original.ar: no text (scanned_or_empty)
- doc treaty.ae-lb.1998.original.ar: no text (scanned_or_empty)
- doc lb.mof.treaty-refund-form.d14.ar: no text (scanned_or_empty)
- doc lb.mof.budget-law.144.2019.ar: Arabic text layer garbled (letters reversed or missing); register the page of uaelegislation.gov.ae or another source whose text copies correctly
- doc om.taxauthority.income-tax-law.2017.ar: Arabic text layer garbled (letters reversed or missing); register the page of uaelegislation.gov.ae or another source whose text copies correctly
- doc om.mjla.top-up-tax-amendment.101-2026.ar: Arabic text layer garbled (letters reversed or missing); register the page of uaelegislation.gov.ae or another source whose text copies correctly
- doc om.mjla.top-up-tax-law.70-2024.ar: Arabic text layer garbled (letters reversed or missing); register the page of uaelegislation.gov.ae or another source whose text copies correctly
- doc np.ird.finance-act.2083.ne: no text (scanned_or_empty)
- doc np.gazette.finance-ordinance.2083.ne: no text (scanned_or_empty)
- doc np.gazette.share-gains-relief.2083.ne: no text (scanned_or_empty)

## Warnings

- doc treaty.jo-sg.2021.protocol.en: same bytes as treaty.jo-sg.2021.original.en; sliced once
- doc treaty.jo-sa.2016.protocol.ar: same bytes as treaty.jo-sa.2016.original.ar; sliced once
- doc jo.oecd.mli.parties.20261112.en: same bytes as il.oecd.mli.signatories.20261112.en; sliced once
- doc treaty.hk-om.hkird.negotiations.en: same bytes as il.ird.hk-tax-agreement-negotiations.en; sliced once
- doc bt.oecd.mli.signatories.20261112.en: same bytes as il.oecd.mli.signatories.20261112.en; sliced once
- clause kr.income-tax-act.20260701.ko#17.2: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#17.3: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#17.4: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#17.5: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#17.6: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#21.2: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#21.3: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#21.4: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#21.5: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#37.2: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#37.3: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#37.4: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#70.2: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#70.3: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#70.4: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#70.5: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#70.6: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#89.2: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#89.3: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#95.2: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#95.3: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#95.4: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#95.5: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#95.6: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#95.7: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#118-9.2: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#118-10.2: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#118-10.3: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#118-10.4: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#118-10.5: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#118-10.6: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#118-12.2: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#118-13.2: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#118-13.3: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#118-14.2: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#118-14.3: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#118-15.2: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#118-15.3: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#118-15.4: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#118-15.5: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#118-15.6: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#118-16.2: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#118-16.3: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#118-16.4: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#118-16.5: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#118-17.2: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#118-17.3: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#118-17.4: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#118-18.2: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#126.2: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#126.3: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#126.4: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#126.5: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#126.6: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#127.2: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#127.3: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#127.4: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#127.5: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#127.6: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#127.7: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#127.8: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#156.2: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#156.3: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#156.4: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#156.5: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#156.6: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#156.7: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#156.8: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#156.9: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#156.10: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#156.11: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#156.12: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#156.13: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#156.14: duplicate cite_id, later one dropped
- clause kr.income-tax-act.20260701.ko#156.15: duplicate cite_id, later one dropped
- treaty id-th: in_force_from empty; take the date of entry into force from the treaty list, the announcement or the treaty itself
- treaty jo-qa: in_force_from empty; take the date of entry into force from the treaty list, the announcement or the treaty itself
- treaty jo-pk: in_force_from empty; take the date of entry into force from the treaty list, the announcement or the treaty itself
- treaty jo-sa: in_force_from empty; take the date of entry into force from the treaty list, the announcement or the treaty itself
- treaty id-jo: in_force_from empty; take the date of entry into force from the treaty list, the announcement or the treaty itself
- treaty bh-lb: in_force_from empty; take the date of entry into force from the treaty list, the announcement or the treaty itself
- treaty jo-lb: in_force_from empty; take the date of entry into force from the treaty list, the announcement or the treaty itself
- treaty lb-om: in_force_from empty; take the date of entry into force from the treaty list, the announcement or the treaty itself
- treaty ae-lb: in_force_from empty; take the date of entry into force from the treaty list, the announcement or the treaty itself
- treaty om-qa: in_force_from empty; take the date of entry into force from the treaty list, the announcement or the treaty itself
- treaty ae-pk: in_force_from empty; take the date of entry into force from the treaty list, the announcement or the treaty itself
- treaty id-pk: in_force_from empty; take the date of entry into force from the treaty list, the announcement or the treaty itself
- treaty my-pk: in_force_from empty; take the date of entry into force from the treaty list, the announcement or the treaty itself
- treaty pk-qa: in_force_from empty; take the date of entry into force from the treaty list, the announcement or the treaty itself
- treaty pk-sg: in_force_from empty; take the date of entry into force from the treaty list, the announcement or the treaty itself
- treaty pk-th: in_force_from empty; take the date of entry into force from the treaty list, the announcement or the treaty itself
- treaty id-sa: in_force_from empty; take the date of entry into force from the treaty list, the announcement or the treaty itself
- treaty bd-bt: in_force_from empty; take the date of entry into force from the treaty list, the announcement or the treaty itself
- treaty np-qa: in_force_from empty; take the date of entry into force from the treaty list, the announcement or the treaty itself
- treaty bd-np: in_force_from empty; take the date of entry into force from the treaty list, the announcement or the treaty itself
- treaty np-pk: in_force_from empty; take the date of entry into force from the treaty list, the announcement or the treaty itself
- param sg-vn.outbound_wht.dividend_rate_reduced: effective_from 1993-01-01 is before the treaty entered into force (1994-09-09); check the article on entry into force (a treaty may apply from an earlier date) and say which in the note
- param sg-vn.outbound_wht.holding_pct_min: effective_from 1993-01-01 is before the treaty entered into force (1994-09-09); check the article on entry into force (a treaty may apply from an earlier date) and say which in the note
- param sg-vn.outbound_wht.holding_amount_min: effective_from 1993-01-01 is before the treaty entered into force (1994-09-09); check the article on entry into force (a treaty may apply from an earlier date) and say which in the note
- param sg-vn.outbound_wht.dividend_rate_mid: effective_from 1993-01-01 is before the treaty entered into force (1994-09-09); check the article on entry into force (a treaty may apply from an earlier date) and say which in the note
- param sg-vn.outbound_wht.holding_pct_min.mid: effective_from 1993-01-01 is before the treaty entered into force (1994-09-09); check the article on entry into force (a treaty may apply from an earlier date) and say which in the note
- param sg-vn.outbound_wht.dividend_rate_other: effective_from 1993-01-01 is before the treaty entered into force (1994-09-09); check the article on entry into force (a treaty may apply from an earlier date) and say which in the note
- param in-sg.outbound_wht.holding_pct_min: effective_from 1994-04-01 is before the treaty entered into force (1994-05-27); check the article on entry into force (a treaty may apply from an earlier date) and say which in the note
- param in-sg.outbound_wht.dividend_rate_reduced: effective_from 1994-04-01 is before the treaty entered into force (1994-05-27); check the article on entry into force (a treaty may apply from an earlier date) and say which in the note
- param in-sg.outbound_wht.dividend_rate_other: effective_from 1994-04-01 is before the treaty entered into force (1994-05-27); check the article on entry into force (a treaty may apply from an earlier date) and say which in the note
- param my-th.outbound_wht.my_source_dividend_additional_tax_exempt: effective_from 1983-01-01 is before the treaty entered into force (1983-02-02); check the article on entry into force (a treaty may apply from an earlier date) and say which in the note
- param my-th.outbound_wht.th_source_dividend_cap_industrial: effective_from 1983-01-01 is before the treaty entered into force (1983-02-02); check the article on entry into force (a treaty may apply from an earlier date) and say which in the note
- param my-th.outbound_wht.th_source_dividend_cap_other_qualifying_company: effective_from 1983-01-01 is before the treaty entered into force (1983-02-02); check the article on entry into force (a treaty may apply from an earlier date) and say which in the note
- param my-th.outbound_wht.th_source_voting_share_threshold: effective_from 1983-01-01 is before the treaty entered into force (1983-02-02); check the article on entry into force (a treaty may apply from an earlier date) and say which in the note
- param kr-my.outbound_wht.dividend_rate_reduced: effective_from 1982-01-01 is before the treaty entered into force (1983-01-02); check the article on entry into force (a treaty may apply from an earlier date) and say which in the note
- param kr-my.outbound_wht.holding_pct_min: effective_from 1982-01-01 is before the treaty entered into force (1983-01-02); check the article on entry into force (a treaty may apply from an earlier date) and say which in the note
- param kr-my.outbound_wht.dividend_rate_other: effective_from 1982-01-01 is before the treaty entered into force (1983-01-02); check the article on entry into force (a treaty may apply from an earlier date) and say which in the note
- param my-th.inbound.indirect_credit_holding_pct_min: effective_from 1983-01-01 is before the treaty entered into force (1983-02-02); check the article on entry into force (a treaty may apply from an earlier date) and say which in the note
- param sg-vn.inbound.indirect_credit_holding_pct_min: effective_from 1993-01-01 is before the treaty entered into force (1994-09-09); check the article on entry into force (a treaty may apply from an earlier date) and say which in the note
- th.outbound_wht.dividend_wht_rate cites th.rc3.rates.th#all: a law is cited by provision; fix the slicer or record 'th.rc3.rates.th sliced as whole/page' in session_log.md (§4.3)
- th.final.cit_rate cites th.rc3.rates.th#all: a law is cited by provision; fix the slicer or record 'th.rc3.rates.th sliced as whole/page' in session_log.md (§4.3)
- th.final.progressive_bracket_1_rate cites th.rc3.rates.th#all: a law is cited by provision; fix the slicer or record 'th.rc3.rates.th sliced as whole/page' in session_log.md (§4.3)
- th.final.progressive_bracket_1_upper cites th.rc3.rates.th#all: a law is cited by provision; fix the slicer or record 'th.rc3.rates.th sliced as whole/page' in session_log.md (§4.3)
- th.final.progressive_bracket_2_rate cites th.rc3.rates.th#all: a law is cited by provision; fix the slicer or record 'th.rc3.rates.th sliced as whole/page' in session_log.md (§4.3)
- th.final.progressive_bracket_2_upper cites th.rc3.rates.th#all: a law is cited by provision; fix the slicer or record 'th.rc3.rates.th sliced as whole/page' in session_log.md (§4.3)
- th.final.progressive_bracket_3_rate cites th.rc3.rates.th#all: a law is cited by provision; fix the slicer or record 'th.rc3.rates.th sliced as whole/page' in session_log.md (§4.3)
- th.final.progressive_bracket_3_upper cites th.rc3.rates.th#all: a law is cited by provision; fix the slicer or record 'th.rc3.rates.th sliced as whole/page' in session_log.md (§4.3)
- th.final.progressive_bracket_4_rate cites th.rc3.rates.th#all: a law is cited by provision; fix the slicer or record 'th.rc3.rates.th sliced as whole/page' in session_log.md (§4.3)
- th.final.progressive_bracket_4_upper cites th.rc3.rates.th#all: a law is cited by provision; fix the slicer or record 'th.rc3.rates.th sliced as whole/page' in session_log.md (§4.3)
- th.final.progressive_bracket_5_rate cites th.rc3.rates.th#all: a law is cited by provision; fix the slicer or record 'th.rc3.rates.th sliced as whole/page' in session_log.md (§4.3)
- th.final.progressive_bracket_5_upper cites th.rc3.rates.th#all: a law is cited by provision; fix the slicer or record 'th.rc3.rates.th sliced as whole/page' in session_log.md (§4.3)
- th.final.progressive_bracket_6_rate cites th.rc3.rates.th#all: a law is cited by provision; fix the slicer or record 'th.rc3.rates.th sliced as whole/page' in session_log.md (§4.3)
- th.final.progressive_bracket_6_upper cites th.rc3.rates.th#all: a law is cited by provision; fix the slicer or record 'th.rc3.rates.th sliced as whole/page' in session_log.md (§4.3)
- th.final.progressive_bracket_7_rate cites th.rc3.rates.th#all: a law is cited by provision; fix the slicer or record 'th.rc3.rates.th sliced as whole/page' in session_log.md (§4.3)
- th.restructure.gain_tax_rate cites th.rc3.rates.th#all: a law is cited by provision; fix the slicer or record 'th.rc3.rates.th sliced as whole/page' in session_log.md (§4.3)
- th.restructure.resident_gain_tax_rate cites th.rc3.rates.th#all: a law is cited by provision; fix the slicer or record 'th.rc3.rates.th sliced as whole/page' in session_log.md (§4.3)
- th.restructure.stamp_rate cites th.rc6.stamp.th#all: a law is cited by provision; fix the slicer or record 'th.rc6.stamp.th sliced as whole/page' in session_log.md (§4.3)
- th.restructure.stamp_base cites th.rc6.stamp.th#all: a law is cited by provision; fix the slicer or record 'th.rc6.stamp.th sliced as whole/page' in session_log.md (§4.3)
- id.final.cit_rate cites id.tax-law-compilation-2022#p184: a law is cited by provision; fix the slicer or record 'id.tax-law-compilation-2022 sliced as whole/page' in session_log.md (§4.3)
- id.inbound.foreign_dividend_exempt_if_invested cites id.tax-law-compilation-2022#p133: a law is cited by provision; fix the slicer or record 'id.tax-law-compilation-2022 sliced as whole/page' in session_log.md (§4.3)
- vn.final.cit_rate cites vn.law.cit2025.en#all: a law is cited by provision; fix the slicer or record 'vn.law.cit2025.en sliced as whole/page' in session_log.md (§4.3)
- vn.inbound.foreign_income_taxable cites vn.law.cit2025.en#all: a law is cited by provision; fix the slicer or record 'vn.law.cit2025.en sliced as whole/page' in session_log.md (§4.3)
- vn.inbound.foreign_tax_credit_cap cites vn.law.cit2025.en#all: a law is cited by provision; fix the slicer or record 'vn.law.cit2025.en sliced as whole/page' in session_log.md (§4.3)
- vn.residence.worldwide_tax_scope cites vn.law.cit2025.en#all: a law is cited by provision; fix the slicer or record 'vn.law.cit2025.en sliced as whole/page' in session_log.md (§4.3)
- ae-jp.outbound_wht.dividend_rate_parent cites treaty.ae-jp.2013.summary.en#all: a treaty is cited by provision; fix the slicer or record 'treaty.ae-jp.2013.summary.en sliced as whole/page' in session_log.md (§4.3)
- ae-jp.outbound_wht.dividend_rate_other cites treaty.ae-jp.2013.summary.en#all: a treaty is cited by provision; fix the slicer or record 'treaty.ae-jp.2013.summary.en sliced as whole/page' in session_log.md (§4.3)
- ae-jp.outbound_wht.interest_rate_government cites treaty.ae-jp.2013.summary.en#all: a treaty is cited by provision; fix the slicer or record 'treaty.ae-jp.2013.summary.en sliced as whole/page' in session_log.md (§4.3)
- ae-jp.outbound_wht.interest_rate cites treaty.ae-jp.2013.summary.en#all: a treaty is cited by provision; fix the slicer or record 'treaty.ae-jp.2013.summary.en sliced as whole/page' in session_log.md (§4.3)
- ae-jp.outbound_wht.royalty_rate cites treaty.ae-jp.2013.summary.en#all: a treaty is cited by provision; fix the slicer or record 'treaty.ae-jp.2013.summary.en sliced as whole/page' in session_log.md (§4.3)
- ae-jp.anti_abuse.ppt_applies cites treaty.ae-jp.2013.mli.en#all: a treaty is cited by provision; fix the slicer or record 'treaty.ae-jp.2013.mli.en sliced as whole/page' in session_log.md (§4.3)
- id.residence.residence_days_threshold cites id.tax-law-compilation-2022#p121: a law is cited by provision; fix the slicer or record 'id.tax-law-compilation-2022 sliced as whole/page' in session_log.md (§4.3)
- id.residence.residence_test cites id.tax-law-compilation-2022#p121: a law is cited by provision; fix the slicer or record 'id.tax-law-compilation-2022 sliced as whole/page' in session_log.md (§4.3)
- id.final.individual_top_rate cites id.tax-law-compilation-2022#p184: a law is cited by provision; fix the slicer or record 'id.tax-law-compilation-2022 sliced as whole/page' in session_log.md (§4.3)
- id.cfc.overseas_dividend_receipt_time cites id.tax-law-compilation-2022#p187: a law is cited by provision; fix the slicer or record 'id.tax-law-compilation-2022 sliced as whole/page' in session_log.md (§4.3)
- id.anti_abuse.substance_over_form cites id.tax-law-compilation-2022#p189: a law is cited by provision; fix the slicer or record 'id.tax-law-compilation-2022 sliced as whole/page' in session_log.md (§4.3)
- ae.final.in_scope_mne_dmtt_applies cites ae.cabinet142.2024.dmtt.en#p2: a regulation is cited by provision; fix the slicer or record 'ae.cabinet142.2024.dmtt.en sliced as whole/page' in session_log.md (§4.3)
- id.cfc.control_pct_min cites id.tax-law-compilation-2022#p188: a law is cited by provision; fix the slicer or record 'id.tax-law-compilation-2022 sliced as whole/page' in session_log.md (§4.3)
- id.cfc.control_pct_min.joint cites id.tax-law-compilation-2022#p188: a law is cited by provision; fix the slicer or record 'id.tax-law-compilation-2022 sliced as whole/page' in session_log.md (§4.3)
- id.cfc.inclusion_rate cites id.tax-law-compilation-2022#p184: a law is cited by provision; fix the slicer or record 'id.tax-law-compilation-2022 sliced as whole/page' in session_log.md (§4.3)
- id.cfc.invested_profit_share_min cites id.tax-law-compilation-2022#p133: a law is cited by provision; fix the slicer or record 'id.tax-law-compilation-2022 sliced as whole/page' in session_log.md (§4.3)
- id.final.progressive_bracket_1_rate cites id.tax-law-compilation-2022#p184: a law is cited by provision; fix the slicer or record 'id.tax-law-compilation-2022 sliced as whole/page' in session_log.md (§4.3)
- id.final.progressive_bracket_1_upper cites id.tax-law-compilation-2022#p184: a law is cited by provision; fix the slicer or record 'id.tax-law-compilation-2022 sliced as whole/page' in session_log.md (§4.3)
- id.final.progressive_bracket_2_rate cites id.tax-law-compilation-2022#p184: a law is cited by provision; fix the slicer or record 'id.tax-law-compilation-2022 sliced as whole/page' in session_log.md (§4.3)
- id.final.progressive_bracket_2_upper cites id.tax-law-compilation-2022#p184: a law is cited by provision; fix the slicer or record 'id.tax-law-compilation-2022 sliced as whole/page' in session_log.md (§4.3)
- id.final.progressive_bracket_3_rate cites id.tax-law-compilation-2022#p184: a law is cited by provision; fix the slicer or record 'id.tax-law-compilation-2022 sliced as whole/page' in session_log.md (§4.3)
- id.final.progressive_bracket_3_upper cites id.tax-law-compilation-2022#p184: a law is cited by provision; fix the slicer or record 'id.tax-law-compilation-2022 sliced as whole/page' in session_log.md (§4.3)
- id.final.progressive_bracket_4_rate cites id.tax-law-compilation-2022#p184: a law is cited by provision; fix the slicer or record 'id.tax-law-compilation-2022 sliced as whole/page' in session_log.md (§4.3)
- id.final.progressive_bracket_4_upper cites id.tax-law-compilation-2022#p184: a law is cited by provision; fix the slicer or record 'id.tax-law-compilation-2022 sliced as whole/page' in session_log.md (§4.3)
- id.final.progressive_bracket_5_rate cites id.tax-law-compilation-2022#p184: a law is cited by provision; fix the slicer or record 'id.tax-law-compilation-2022 sliced as whole/page' in session_log.md (§4.3)
- id.final.dividend_tax_rate cites id.tax-law-compilation-2022#p185: a law is cited by provision; fix the slicer or record 'id.tax-law-compilation-2022 sliced as whole/page' in session_log.md (§4.3)
- kr-vn.anti_abuse.lob_main_purpose_applies cites treaty.kr-vn.2019.protocol.mofa.text#p22: a treaty is cited by provision; fix the slicer or record 'treaty.kr-vn.2019.protocol.mofa.text sliced as whole/page' in session_log.md (§4.3)
- kr-vn.anti_abuse.lob_control_applies cites treaty.kr-vn.2019.protocol.mofa.text#p22: a treaty is cited by provision; fix the slicer or record 'treaty.kr-vn.2019.protocol.mofa.text sliced as whole/page' in session_log.md (§4.3)
- kr-vn.anti_abuse.ppt_applies cites treaty.kr-vn.2019.protocol.mofa.text#p22: a treaty is cited by provision; fix the slicer or record 'treaty.kr-vn.2019.protocol.mofa.text sliced as whole/page' in session_log.md (§4.3)
- bh.residence.mne_entity_resident cites bh.law.mne-tax.2024.en#all: a law is cited by provision; fix the slicer or record 'bh.law.mne-tax.2024.en sliced as whole/page' in session_log.md (§4.3)
- bh.penalty.mne_late_payment_pct_per_month cites bh.law.mne-tax.2024.en#all: a law is cited by provision; fix the slicer or record 'bh.law.mne-tax.2024.en sliced as whole/page' in session_log.md (§4.3)
- pk.cfc.income_inclusion_rule_applies cites pk.ito2001.current2026.en#p228: a law is cited by provision; fix the slicer or record 'pk.ito2001.current2026.en sliced as whole/page' in session_log.md (§4.3)
- pk.anti_abuse.gaar_applies cites pk.ito2001.current2026.en#p227: a law is cited by provision; fix the slicer or record 'pk.ito2001.current2026.en sliced as whole/page' in session_log.md (§4.3)
- pk.inbound.foreign_tax_credit_available cites pk.ito2001.current2026.en#p215: a law is cited by provision; fix the slicer or record 'pk.ito2001.current2026.en sliced as whole/page' in session_log.md (§4.3)
- pk.outbound_wht.dividend_rate_general cites pk.ito2001.current2026.en#p555: a law is cited by provision; fix the slicer or record 'pk.ito2001.current2026.en sliced as whole/page' in session_log.md (§4.3)
- pk.residence.residence_days_min cites pk.ito2001.current2026.en#p170: a law is cited by provision; fix the slicer or record 'pk.ito2001.current2026.en sliced as whole/page' in session_log.md (§4.3)
- pk.residence.incorporated_in_pakistan cites pk.ito2001.current2026.en#p171: a law is cited by provision; fix the slicer or record 'pk.ito2001.current2026.en sliced as whole/page' in session_log.md (§4.3)
- pk.penalty.default_surcharge_pct_per_year cites pk.ito2001.current2026.en#p447: a law is cited by provision; fix the slicer or record 'pk.ito2001.current2026.en sliced as whole/page' in session_log.md (§4.3)
- pk.restructure.business_to_wholly_owned_company_nonrecognition cites pk.ito2001.current2026.en#p180: a law is cited by provision; fix the slicer or record 'pk.ito2001.current2026.en sliced as whole/page' in session_log.md (§4.3)
- pk.restructure.wholly_owned_group_asset_transfer_nonrecognition cites pk.ito2001.current2026.en#p183: a law is cited by provision; fix the slicer or record 'pk.ito2001.current2026.en sliced as whole/page' in session_log.md (§4.3)
- pk.final.dividend_tax_rate_general cites pk.ito2001.current2026.en#p534: a law is cited by provision; fix the slicer or record 'pk.ito2001.current2026.en sliced as whole/page' in session_log.md (§4.3)
- qa.residence.residence_test.company cites qa.gta.income-tax-law-regulations-2024.ar#p7: a law is cited by provision; fix the slicer or record 'qa.gta.income-tax-law-regulations-2024.ar sliced as whole/page' in session_log.md (§4.3)
- qa.residence.residence_test.individual cites qa.gta.income-tax-law-regulations-2024.ar#p7: a law is cited by provision; fix the slicer or record 'qa.gta.income-tax-law-regulations-2024.ar sliced as whole/page' in session_log.md (§4.3)
- qa.final.cit_rate.company cites qa.moj.law24-2018.ar#all: a law is cited by provision; fix the slicer or record 'qa.moj.law24-2018.ar sliced as whole/page' in session_log.md (§4.3)
- qa.inbound.foreign_dividend_taxable.company cites qa.moj.law11-2022.ar#all: a law is cited by provision; fix the slicer or record 'qa.moj.law11-2022.ar sliced as whole/page' in session_log.md (§4.3)
- qa.inbound.ftc_method.company cites qa.moj.law11-2022.ar#all: a law is cited by provision; fix the slicer or record 'qa.moj.law11-2022.ar sliced as whole/page' in session_log.md (§4.3)
- qa.restructure.group_safe_harbour_pct_min.company cites qa.moj.cabinet-decision3-2026.ar#all: a regulation is cited by provision; fix the slicer or record 'qa.moj.cabinet-decision3-2026.ar sliced as whole/page' in session_log.md (§4.3)
- qa.anti_abuse.gaar_applies cites qa.moj.law11-2022.ar#all: a law is cited by provision; fix the slicer or record 'qa.moj.law11-2022.ar sliced as whole/page' in session_log.md (§4.3)
- qa.penalty.late_interest_pct_per_month cites qa.moj.law11-2022.ar#all: a law is cited by provision; fix the slicer or record 'qa.moj.law11-2022.ar sliced as whole/page' in session_log.md (§4.3)
- qa.penalty.late_interest_cap_pct cites qa.moj.law11-2022.ar#all: a law is cited by provision; fix the slicer or record 'qa.moj.law11-2022.ar sliced as whole/page' in session_log.md (§4.3)
- qa.penalty.fine_pct_incorrect_information cites qa.moj.law22-2024.ar#all: a law is cited by provision; fix the slicer or record 'qa.moj.law22-2024.ar sliced as whole/page' in session_log.md (§4.3)
- qa.penalty.late_penalty_start cites qa.moj.law11-2022.ar#all: a law is cited by provision; fix the slicer or record 'qa.moj.law11-2022.ar sliced as whole/page' in session_log.md (§4.3)
- qa.final.qatari_resident_individual_gross_income_exempt cites qa.moj.law11-2022.ar#all: a law is cited by provision; fix the slicer or record 'qa.moj.law11-2022.ar sliced as whole/page' in session_log.md (§4.3)
- qa.restructure.individual_securities_gain_exempt_without_taxable_activity cites qa.moj.law11-2022.ar#all: a law is cited by provision; fix the slicer or record 'qa.moj.law11-2022.ar sliced as whole/page' in session_log.md (§4.3)
- qa.inbound.foreign_dividend_exempt.qatari_resident_individual cites qa.moj.law24-2018.ar#all: a law is cited by provision; fix the slicer or record 'qa.moj.law24-2018.ar sliced as whole/page' in session_log.md (§4.3)
- qa.cfc.income_inclusion_rule_applies_to_large_mne.company cites qa.gta.pillar-two-regulations-2026.en#p4: a regulation is cited by provision; fix the slicer or record 'qa.gta.pillar-two-regulations-2026.en sliced as whole/page' in session_log.md (§4.3)
- sa.outbound_wht.dividend_wht_rate cites sa.mof.decision-25-2023-annex.ar#all: a regulation is cited by provision; fix the slicer or record 'sa.mof.decision-25-2023-annex.ar sliced as whole/page' in session_log.md (§4.3)
- sa.outbound_wht.dividend_wht_rate.oil_gas cites sa.income-tax-regulation.ar#p35: a regulation is cited by provision; fix the slicer or record 'sa.income-tax-regulation.ar sliced as whole/page' in session_log.md (§4.3)
- sa.penalty.late_interest_pct_per_30_days cites sa.income-tax-regulation.ar#p39: a regulation is cited by provision; fix the slicer or record 'sa.income-tax-regulation.ar sliced as whole/page' in session_log.md (§4.3)
- vn.absent.3 cites vn.law.cit2025.en#all: a law is cited by provision; fix the slicer or record 'vn.law.cit2025.en sliced as whole/page' in session_log.md (§4.3)
- vn.absent.cfc cites vn.law.cit2025.en#all: a law is cited by provision; fix the slicer or record 'vn.law.cit2025.en sliced as whole/page' in session_log.md (§4.3)
- vn.absent.company.outbound_wht cites vn.law.cit2025.en#all: a law is cited by provision; fix the slicer or record 'vn.law.cit2025.en sliced as whole/page' in session_log.md (§4.3)
- vn.absent.company.anti_abuse cites vn.law.cit2025.en#all: a law is cited by provision; fix the slicer or record 'vn.law.cit2025.en sliced as whole/page' in session_log.md (§4.3)
- bh.absent.2 cites bh.law.income-tax.1979.ar#all: a law is cited by provision; fix the slicer or record 'bh.law.income-tax.1979.ar sliced as whole/page' in session_log.md (§4.3)
- bh.absent.3 cites bh.law.mne-tax.2024.en#all: a law is cited by provision; fix the slicer or record 'bh.law.mne-tax.2024.en sliced as whole/page' in session_log.md (§4.3)
- bh.absent.4 cites bh.law.mne-tax.2024.en#all: a law is cited by provision; fix the slicer or record 'bh.law.mne-tax.2024.en sliced as whole/page' in session_log.md (§4.3)
- bh.absent.9 cites bh.law.income-tax.1979.ar#all: a law is cited by provision; fix the slicer or record 'bh.law.income-tax.1979.ar sliced as whole/page' in session_log.md (§4.3)
- bh.absent.company.outbound_wht cites bh.law.income-tax.1979.ar#all: a law is cited by provision; fix the slicer or record 'bh.law.income-tax.1979.ar sliced as whole/page' in session_log.md (§4.3)
- bh.absent.company.inbound cites bh.law.income-tax.1979.ar#all: a law is cited by provision; fix the slicer or record 'bh.law.income-tax.1979.ar sliced as whole/page' in session_log.md (§4.3)
- bh.absent.company.final cites bh.law.income-tax.1979.ar#all: a law is cited by provision; fix the slicer or record 'bh.law.income-tax.1979.ar sliced as whole/page' in session_log.md (§4.3)
- bh.absent.company.cfc cites bh.law.mne-tax.2024.en#all: a law is cited by provision; fix the slicer or record 'bh.law.mne-tax.2024.en sliced as whole/page' in session_log.md (§4.3)
- bh.absent.company.anti_abuse cites bh.law.mne-tax.2024.en#all: a law is cited by provision; fix the slicer or record 'bh.law.mne-tax.2024.en sliced as whole/page' in session_log.md (§4.3)
- bh.absent.company.restructure cites bh.law.income-tax.1979.ar#all: a law is cited by provision; fix the slicer or record 'bh.law.income-tax.1979.ar sliced as whole/page' in session_log.md (§4.3)
- bh.absent.company.exit cites bh.law.income-tax.1979.ar#all: a law is cited by provision; fix the slicer or record 'bh.law.income-tax.1979.ar sliced as whole/page' in session_log.md (§4.3)
- bh.absent.individual.outbound_wht cites bh.law.income-tax.1979.ar#all: a law is cited by provision; fix the slicer or record 'bh.law.income-tax.1979.ar sliced as whole/page' in session_log.md (§4.3)
- bh.absent.individual.inbound cites bh.law.income-tax.1979.ar#all: a law is cited by provision; fix the slicer or record 'bh.law.income-tax.1979.ar sliced as whole/page' in session_log.md (§4.3)
- bh.absent.individual.final cites bh.law.income-tax.1979.ar#all: a law is cited by provision; fix the slicer or record 'bh.law.income-tax.1979.ar sliced as whole/page' in session_log.md (§4.3)
- bh.absent.individual.residence cites bh.law.mne-tax.2024.en#all: a law is cited by provision; fix the slicer or record 'bh.law.mne-tax.2024.en sliced as whole/page' in session_log.md (§4.3)
- bh.absent.individual.cfc cites bh.law.mne-tax.2024.en#all: a law is cited by provision; fix the slicer or record 'bh.law.mne-tax.2024.en sliced as whole/page' in session_log.md (§4.3)
- bh.absent.individual.anti_abuse cites bh.law.mne-tax.2024.en#all: a law is cited by provision; fix the slicer or record 'bh.law.mne-tax.2024.en sliced as whole/page' in session_log.md (§4.3)
- bh.absent.individual.penalty cites bh.law.income-tax.1979.ar#all: a law is cited by provision; fix the slicer or record 'bh.law.income-tax.1979.ar sliced as whole/page' in session_log.md (§4.3)
- bh.absent.individual.restructure cites bh.law.income-tax.1979.ar#all: a law is cited by provision; fix the slicer or record 'bh.law.income-tax.1979.ar sliced as whole/page' in session_log.md (§4.3)
- bh.absent.individual.exit cites bh.law.income-tax.1979.ar#all: a law is cited by provision; fix the slicer or record 'bh.law.income-tax.1979.ar sliced as whole/page' in session_log.md (§4.3)
- pk.absent.company.exit cites pk.ito2001.current2026.en#p162: a law is cited by provision; fix the slicer or record 'pk.ito2001.current2026.en sliced as whole/page' in session_log.md (§4.3)
- pk.absent.individual.exit cites pk.ito2001.current2026.en#p162: a law is cited by provision; fix the slicer or record 'pk.ito2001.current2026.en sliced as whole/page' in session_log.md (§4.3)
- qa.absent.company.outbound_wht cites qa.moj.law24-2018.ar#all: a law is cited by provision; fix the slicer or record 'qa.moj.law24-2018.ar sliced as whole/page' in session_log.md (§4.3)
- qa.absent.individual.outbound_wht cites qa.moj.law24-2018.ar#all: a law is cited by provision; fix the slicer or record 'qa.moj.law24-2018.ar sliced as whole/page' in session_log.md (§4.3)
- qa.absent.individual.cfc cites qa.gta.pillar-two-regulations-2026.en#p54: a regulation is cited by provision; fix the slicer or record 'qa.gta.pillar-two-regulations-2026.en sliced as whole/page' in session_log.md (§4.3)
- qa.absent.company.exit cites qa.moj.law24-2018.ar#all: a law is cited by provision; fix the slicer or record 'qa.moj.law24-2018.ar sliced as whole/page' in session_log.md (§4.3)
- qa.absent.individual.exit cites qa.moj.law24-2018.ar#all: a law is cited by provision; fix the slicer or record 'qa.moj.law24-2018.ar sliced as whole/page' in session_log.md (§4.3)

## Gaps

Cells of jurisdiction | category with neither a document nor an absence record:

- id|10
- vn|10
- my|10
- ae|10
- kr|10
- in|10
- il|8
- il|page_treaties
- iq|3
- iq|4
- iq|5
- iq|6
- iq|7
- iq|8
- iq|page_rates
- iq|page_deadlines
- jo|5
- jo|6
- jo|8
- jo|page_rates
- jo|page_deadlines
- lb|3
- lb|4
- lb|5
- lb|6
- lb|page_rates
- lb|page_deadlines
- om|3
- om|5
- mv|5
- bt|3
- bt|5
- bt|6
- bt|7
- bt|8
- bt|page_treaties
- np|5
- np|7

Cells of jurisdiction | subject | slot with neither a parameter nor an absence record:

- id|company|penalty
- id|company|restructure
- id|company|exit
- id|individual|penalty
- id|individual|restructure
- id|individual|exit
- vn|company|penalty
- vn|company|restructure
- vn|company|exit
- vn|individual|penalty
- vn|individual|restructure
- vn|individual|exit
- my|company|penalty
- my|company|restructure
- my|company|exit
- my|individual|penalty
- my|individual|restructure
- my|individual|exit
- ae|company|penalty
- ae|company|restructure
- ae|company|exit
- ae|individual|penalty
- ae|individual|restructure
- ae|individual|exit
- kr|company|penalty
- kr|company|restructure
- kr|company|exit
- kr|individual|penalty
- kr|individual|restructure
- kr|individual|exit
- in|company|penalty
- in|company|restructure
- in|company|exit
- in|individual|penalty
- in|individual|restructure
- in|individual|exit
- il|company|outbound_wht
- il|individual|outbound_wht
- iq|company|outbound_wht
- iq|company|inbound
- iq|company|cfc
- iq|company|anti_abuse
- iq|company|restructure
- iq|company|exit
- iq|individual|outbound_wht
- iq|individual|cfc
- iq|individual|anti_abuse
- iq|individual|restructure
- iq|individual|exit
- jo|company|cfc
- jo|company|exit
- jo|individual|cfc
- jo|individual|exit
- lb|company|outbound_wht
- lb|company|inbound
- lb|company|final
- lb|company|residence
- lb|company|cfc
- lb|company|anti_abuse
- lb|company|penalty
- lb|company|restructure
- lb|company|exit
- lb|individual|outbound_wht
- lb|individual|inbound
- lb|individual|final
- lb|individual|residence
- lb|individual|cfc
- lb|individual|anti_abuse
- lb|individual|penalty
- lb|individual|restructure
- lb|individual|exit
- om|company|cfc
- om|company|exit
- om|individual|inbound
- om|individual|final
- om|individual|cfc
- om|individual|anti_abuse
- om|individual|penalty
- om|individual|restructure
- om|individual|exit
- mv|company|outbound_wht
- mv|company|inbound
- mv|company|final
- mv|company|residence
- mv|company|cfc
- mv|company|anti_abuse
- mv|company|penalty
- mv|company|restructure
- mv|company|exit
- mv|individual|outbound_wht
- mv|individual|inbound
- mv|individual|final
- mv|individual|residence
- mv|individual|cfc
- mv|individual|anti_abuse
- mv|individual|penalty
- mv|individual|restructure
- mv|individual|exit
- bt|company|inbound
- bt|company|final
- bt|company|cfc
- bt|individual|inbound
- bt|individual|cfc
- np|company|exit
- np|individual|exit

Jurisdictions whose official treaty list is not yet in treaty_list.csv:

- cn: its treaty list is not in treaty_list.csv
- hk: its treaty list is not in treaty_list.csv
- sg: its treaty list is not in treaty_list.csv
- id: its treaty list is not in treaty_list.csv
- vn: its treaty list is not in treaty_list.csv
- my: its treaty list is not in treaty_list.csv
- th: its treaty list is not in treaty_list.csv
- ae: its treaty list is not in treaty_list.csv
- jp: its treaty list is not in treaty_list.csv
- kr: its treaty list is not in treaty_list.csv
- in: its treaty list is not in treaty_list.csv
- bd: its treaty list is not in treaty_list.csv
- il: its treaty list is not in treaty_list.csv
- om: its treaty list is not in treaty_list.csv
- qa: its treaty list is not in treaty_list.csv
- bt: its treaty list is not in treaty_list.csv
- np: its treaty list is not in treaty_list.csv

Pairs of active jurisdictions without a treaty row (status none records "no treaty"):

- ae-bd: no treaty row; the treaty list of ae/bd is not yet in treaty_list.csv
- ae-bh: no treaty row; the treaty list of ae is not yet in treaty_list.csv
- ae-bt: no treaty row; the treaty list of ae/bt is not yet in treaty_list.csv
- ae-il: no treaty row; the treaty list of ae/il is not yet in treaty_list.csv
- ae-jo: no treaty row; the treaty list of ae is not yet in treaty_list.csv
- ae-kw: no treaty row; the treaty list of ae is not yet in treaty_list.csv
- ae-np: no treaty row; the treaty list of ae/np is not yet in treaty_list.csv
- ae-om: no treaty row; the treaty list of ae/om is not yet in treaty_list.csv
- ae-qa: no treaty row; the treaty list of ae/qa is not yet in treaty_list.csv
- bd-bh: no treaty row; the treaty list of bd is not yet in treaty_list.csv
- bd-cn: no treaty row; the treaty list of bd/cn is not yet in treaty_list.csv
- bd-hk: no treaty row; the treaty list of bd/hk is not yet in treaty_list.csv
- bd-id: no treaty row; the treaty list of bd/id is not yet in treaty_list.csv
- bd-il: no treaty row; the treaty list of bd/il is not yet in treaty_list.csv
- bd-in: no treaty row; the treaty list of bd/in is not yet in treaty_list.csv
- bd-iq: no treaty row; the treaty list of bd is not yet in treaty_list.csv
- bd-jo: no treaty row; the treaty list of bd is not yet in treaty_list.csv
- bd-jp: no treaty row; the treaty list of bd/jp is not yet in treaty_list.csv
- bd-kr: no treaty row; the treaty list of bd/kr is not yet in treaty_list.csv
- bd-kw: no treaty row; the treaty list of bd is not yet in treaty_list.csv
- bd-lb: no treaty row; the treaty list of bd is not yet in treaty_list.csv
- bd-my: no treaty row; the treaty list of bd/my is not yet in treaty_list.csv
- bd-om: no treaty row; the treaty list of bd/om is not yet in treaty_list.csv
- bd-pk: no treaty row; the treaty list of bd is not yet in treaty_list.csv
- bd-qa: no treaty row; the treaty list of bd/qa is not yet in treaty_list.csv
- bd-th: no treaty row; the treaty list of bd/th is not yet in treaty_list.csv
- bd-vn: no treaty row; the treaty list of bd/vn is not yet in treaty_list.csv
- bh-bt: no treaty row; the treaty list of bt is not yet in treaty_list.csv
- bh-cn: no treaty row; the treaty list of cn is not yet in treaty_list.csv
- bh-hk: no treaty row; the treaty list of hk is not yet in treaty_list.csv
- bh-id: no treaty row; the treaty list of id is not yet in treaty_list.csv
- bh-il: no treaty row; the treaty list of il is not yet in treaty_list.csv
- bh-in: no treaty row; the treaty list of in is not yet in treaty_list.csv
- bh-iq: neither treaty list names the other; run python database/tools/pairs.py to write the no-treaty row
- bh-jp: no treaty row; the treaty list of jp is not yet in treaty_list.csv
- bh-kr: no treaty row; the treaty list of kr is not yet in treaty_list.csv
- bh-mv: neither treaty list names the other; run python database/tools/pairs.py to write the no-treaty row
- bh-my: no treaty row; the treaty list of my is not yet in treaty_list.csv
- bh-np: no treaty row; the treaty list of np is not yet in treaty_list.csv
- bh-qa: no treaty row; the treaty list of qa is not yet in treaty_list.csv
- bh-sg: no treaty row; the treaty list of sg is not yet in treaty_list.csv
- bh-th: no treaty row; the treaty list of th is not yet in treaty_list.csv
- bh-vn: no treaty row; the treaty list of vn is not yet in treaty_list.csv
- bt-cn: no treaty row; the treaty list of bt/cn is not yet in treaty_list.csv
- bt-hk: no treaty row; the treaty list of bt/hk is not yet in treaty_list.csv
- bt-id: no treaty row; the treaty list of bt/id is not yet in treaty_list.csv
- bt-il: no treaty row; the treaty list of bt/il is not yet in treaty_list.csv
- bt-iq: no treaty row; the treaty list of bt is not yet in treaty_list.csv
- bt-jo: no treaty row; the treaty list of bt is not yet in treaty_list.csv
- bt-jp: no treaty row; the treaty list of bt/jp is not yet in treaty_list.csv
- bt-kr: no treaty row; the treaty list of bt/kr is not yet in treaty_list.csv
- bt-kw: no treaty row; the treaty list of bt is not yet in treaty_list.csv
- bt-lb: no treaty row; the treaty list of bt is not yet in treaty_list.csv
- bt-mv: no treaty row; the treaty list of bt is not yet in treaty_list.csv
- bt-my: no treaty row; the treaty list of bt/my is not yet in treaty_list.csv
- bt-np: no treaty row; the treaty list of bt/np is not yet in treaty_list.csv
- bt-om: no treaty row; the treaty list of bt/om is not yet in treaty_list.csv
- bt-pk: no treaty row; the treaty list of bt is not yet in treaty_list.csv
- bt-qa: no treaty row; the treaty list of bt/qa is not yet in treaty_list.csv
- bt-sa: no treaty row; the treaty list of bt is not yet in treaty_list.csv
- bt-th: no treaty row; the treaty list of bt/th is not yet in treaty_list.csv
- bt-vn: no treaty row; the treaty list of bt/vn is not yet in treaty_list.csv
- cn-iq: no treaty row; the treaty list of cn is not yet in treaty_list.csv
- cn-jo: no treaty row; the treaty list of cn is not yet in treaty_list.csv
- cn-lb: no treaty row; the treaty list of cn is not yet in treaty_list.csv
- cn-mv: no treaty row; the treaty list of cn is not yet in treaty_list.csv
- cn-qa: no treaty row; the treaty list of cn/qa is not yet in treaty_list.csv
- hk-il: no treaty row; the treaty list of hk/il is not yet in treaty_list.csv
- hk-iq: no treaty row; the treaty list of hk is not yet in treaty_list.csv
- hk-lb: no treaty row; the treaty list of hk is not yet in treaty_list.csv
- hk-np: no treaty row; the treaty list of hk/np is not yet in treaty_list.csv
- hk-om: no treaty row; the treaty list of hk/om is not yet in treaty_list.csv
- hk-qa: no treaty row; the treaty list of hk/qa is not yet in treaty_list.csv
- id-il: no treaty row; the treaty list of id/il is not yet in treaty_list.csv
- id-iq: no treaty row; the treaty list of id is not yet in treaty_list.csv
- id-kw: no treaty row; the treaty list of id is not yet in treaty_list.csv
- id-lb: no treaty row; the treaty list of id is not yet in treaty_list.csv
- id-mv: no treaty row; the treaty list of id is not yet in treaty_list.csv
- id-np: no treaty row; the treaty list of id/np is not yet in treaty_list.csv
- id-om: no treaty row; the treaty list of id/om is not yet in treaty_list.csv
- id-qa: no treaty row; the treaty list of id/qa is not yet in treaty_list.csv
- il-in: no treaty row; the treaty list of il/in is not yet in treaty_list.csv
- il-iq: no treaty row; the treaty list of il is not yet in treaty_list.csv
- il-jo: no treaty row; the treaty list of il is not yet in treaty_list.csv
- il-kr: no treaty row; the treaty list of il/kr is not yet in treaty_list.csv
- il-kw: no treaty row; the treaty list of il is not yet in treaty_list.csv
- il-lb: no treaty row; the treaty list of il is not yet in treaty_list.csv
- il-mv: no treaty row; the treaty list of il is not yet in treaty_list.csv
- il-my: no treaty row; the treaty list of il/my is not yet in treaty_list.csv
- il-np: no treaty row; the treaty list of il/np is not yet in treaty_list.csv
- il-om: no treaty row; the treaty list of il/om is not yet in treaty_list.csv
- il-qa: no treaty row; the treaty list of il/qa is not yet in treaty_list.csv
- il-sa: no treaty row; the treaty list of il is not yet in treaty_list.csv
- il-th: no treaty row; the treaty list of il/th is not yet in treaty_list.csv
- il-vn: no treaty row; the treaty list of il/vn is not yet in treaty_list.csv
- in-iq: no treaty row; the treaty list of in is not yet in treaty_list.csv
- in-jo: no treaty row; the treaty list of in is not yet in treaty_list.csv
- in-kw: no treaty row; the treaty list of in is not yet in treaty_list.csv
- in-lb: no treaty row; the treaty list of in is not yet in treaty_list.csv
- in-qa: no treaty row; the treaty list of in/qa is not yet in treaty_list.csv
- iq-jo: neither treaty list names the other; run python database/tools/pairs.py to write the no-treaty row
- iq-jp: no treaty row; the treaty list of jp is not yet in treaty_list.csv
- iq-kr: no treaty row; the treaty list of kr is not yet in treaty_list.csv
- iq-kw: neither treaty list names the other; run python database/tools/pairs.py to write the no-treaty row
- iq-lb: neither treaty list names the other; run python database/tools/pairs.py to write the no-treaty row
- iq-mv: neither treaty list names the other; run python database/tools/pairs.py to write the no-treaty row
- iq-my: no treaty row; the treaty list of my is not yet in treaty_list.csv
- iq-np: no treaty row; the treaty list of np is not yet in treaty_list.csv
- iq-pk: neither treaty list names the other; run python database/tools/pairs.py to write the no-treaty row
- iq-qa: no treaty row; the treaty list of qa is not yet in treaty_list.csv
- iq-sa: neither treaty list names the other; run python database/tools/pairs.py to write the no-treaty row
- iq-sg: no treaty row; the treaty list of sg is not yet in treaty_list.csv
- iq-th: no treaty row; the treaty list of th is not yet in treaty_list.csv
- iq-vn: no treaty row; the treaty list of vn is not yet in treaty_list.csv
- jo-jp: no treaty row; the treaty list of jp is not yet in treaty_list.csv
- jo-kw: named by the treaty list of jo (in_force), kw (in_force); register the treaty (§4.2)
- jo-mv: neither treaty list names the other; run python database/tools/pairs.py to write the no-treaty row
- jo-np: no treaty row; the treaty list of np is not yet in treaty_list.csv
- jo-om: no treaty row; the treaty list of om is not yet in treaty_list.csv
- jo-th: no treaty row; the treaty list of th is not yet in treaty_list.csv
- jo-vn: no treaty row; the treaty list of vn is not yet in treaty_list.csv
- jp-lb: no treaty row; the treaty list of jp is not yet in treaty_list.csv
- jp-mv: no treaty row; the treaty list of jp is not yet in treaty_list.csv
- jp-np: no treaty row; the treaty list of jp/np is not yet in treaty_list.csv
- jp-qa: no treaty row; the treaty list of jp/qa is not yet in treaty_list.csv
- kr-lb: no treaty row; the treaty list of kr is not yet in treaty_list.csv
- kr-mv: no treaty row; the treaty list of kr is not yet in treaty_list.csv
- kr-qa: no treaty row; the treaty list of kr/qa is not yet in treaty_list.csv
- kw-mv: neither treaty list names the other; run python database/tools/pairs.py to write the no-treaty row
- kw-my: no treaty row; the treaty list of my is not yet in treaty_list.csv
- kw-np: no treaty row; the treaty list of np is not yet in treaty_list.csv
- kw-om: no treaty row; the treaty list of om is not yet in treaty_list.csv
- kw-qa: no treaty row; the treaty list of qa is not yet in treaty_list.csv
- lb-mv: neither treaty list names the other; run python database/tools/pairs.py to write the no-treaty row
- lb-np: no treaty row; the treaty list of np is not yet in treaty_list.csv
- lb-sa: neither treaty list names the other; run python database/tools/pairs.py to write the no-treaty row
- lb-sg: no treaty row; the treaty list of sg is not yet in treaty_list.csv
- lb-th: no treaty row; the treaty list of th is not yet in treaty_list.csv
- lb-vn: no treaty row; the treaty list of vn is not yet in treaty_list.csv
- mv-np: no treaty row; the treaty list of np is not yet in treaty_list.csv
- mv-om: no treaty row; the treaty list of om is not yet in treaty_list.csv
- mv-pk: neither treaty list names the other; run python database/tools/pairs.py to write the no-treaty row
- mv-qa: no treaty row; the treaty list of qa is not yet in treaty_list.csv
- mv-sa: neither treaty list names the other; run python database/tools/pairs.py to write the no-treaty row
- mv-sg: no treaty row; the treaty list of sg is not yet in treaty_list.csv
- mv-th: no treaty row; the treaty list of th is not yet in treaty_list.csv
- mv-vn: no treaty row; the treaty list of vn is not yet in treaty_list.csv
- my-np: no treaty row; the treaty list of my/np is not yet in treaty_list.csv
- my-om: no treaty row; the treaty list of my/om is not yet in treaty_list.csv
- my-qa: no treaty row; the treaty list of my/qa is not yet in treaty_list.csv
- np-om: no treaty row; the treaty list of np/om is not yet in treaty_list.csv
- np-sa: no treaty row; the treaty list of np is not yet in treaty_list.csv
- np-sg: no treaty row; the treaty list of np/sg is not yet in treaty_list.csv
- np-vn: no treaty row; the treaty list of np/vn is not yet in treaty_list.csv
- om-sa: no treaty row; the treaty list of om is not yet in treaty_list.csv
- qa-sa: no treaty row; the treaty list of qa is not yet in treaty_list.csv
- qa-sg: no treaty row; the treaty list of qa/sg is not yet in treaty_list.csv
- qa-th: no treaty row; the treaty list of qa/th is not yet in treaty_list.csv
- qa-vn: no treaty row; the treaty list of qa/vn is not yet in treaty_list.csv

Downloads in blocked.csv not yet in doc.csv:

- sg.sda1929 (Singapore Statutes Online answered 403 to a plain request and hung on retries with the fetch tool; not retried with disguised requests. The IRAS page sg.iras.stamp.shares carries the 0.2% rate and the NAV valuation in the meantime.)
- sg.sda1929 (Second plain attempt 2026-10-31 (requests engine, no disguise): the request hung with no answer and was stopped after 120 s; the first attempt answered 403. Not retried with disguised requests. The IRAS page sg.iras.stamp.shares remains the source of the 0.2% rate and the NAV valuation.)
- il.mof.treaties-index (Government host refuses direct requests; web-indexed view is a dynamic shell without treaty records)
- treaty.il-in.1996.original.en (Official Indian original treaty page returned HTTP 403 on direct download)
- treaty.il-in.2015.protocol.en (Indian tax authority and Israel government PDF URLs returned HTTP 403; alternate India Code endpoint failed TLS)
- treaty.ae-il.2021.uae-ratification.ar (Official UAE legislation portal returned HTTP 403 for PDF and HTML; indexed text identifies ratification and signature but is not a downloaded original.)
- jo.istd.treaty-relief-form.ar-en (HTTP 451 Unavailable For Legal Reasons when retrieving official PDF; indexed preview visible but original bytes not obtained)
- treaty.jo-kw.2001.original.ar (HTTP 451 Unavailable For Legal Reasons for official treaty PDF)
- treaty.ae-jo.2016.original.ar (Official PDF connection failed during TLS handshake; original bytes not obtained)
- treaty.in-jo.1999.original.en (India official PDF HTTP 403; Jordan treaty original SSL handshake failure)
- treaty.id-kw.1997.en (Complete 25-page official BPK attachment visible in a web index. The direct collector fetch returned HTTP 403. No official file bytes obtained.)
- treaty.kw-my.2003.en (Malaysia Inland Revenue Board search results still index the full treaty text and the official treaty list records it as in force, but both indexed PDF filenames returned HTTP 404 in the standard collector. No official file bytes were obtained.)
- treaty.in-kw.2006.en (The official Income Tax Department page is indexed with the treaty text, 2007-10-17 entry into force and later-protocol notice, but direct collector requests returned HTTP 403. No official file bytes were obtained.)
- mv.mira.nwt-return-guide.26-1.en (MIRA direct download returns Cloudflare HTTP 403; Internet Archive has no snapshot; web index can display text but cannot provide the original file locally.)
- mv.mira.cfe-schedule5.26-1.en (MIRA direct download HTTP 403; archive CDX has no snapshot; original form unavailable.)

## Repealed-provision stubs left out

- `sg.ita1947#s18A`: 18A. [ Repealed by Act 21 of 2003 ]
- `sg.ita1947#s29`: 29. [ Repealed by Act 19 of 2013 ]
- `sg.ita1947#s30`: 30. [ Repealed by Act 19 of 2013 ]
- `sg.ita1947#s40`: 40. [ Repealed by Act 41 of 2020 ]
- `sg.ita1947#s44`: 44. [ Repealed by Act 19 of 2013 ]
- `sg.ita1947#s44A`: 44A. [ Repealed by Act 19 of 2013 ]
- `sg.ita1947#s48`: 48. [ Repealed by Act 27 of 2009 ]
- `sg.ita1947#s105C`: 105C. [ Repealed by Act 19 of 2013 ]
- `hk.cap112#s5A`: 5A. (Repealed 56 of 1993 s. 3)
- `hk.cap112#s6`: 6. (Repealed 8 of 1983 s. 7)
- `hk.cap112#s7`: 7. (Repealed 56 of 1993 s. 5)
- `hk.cap112#s7B`: 7B. (Repealed 56 of 1993 s. 7)
- `hk.cap112#s11A`: 11A. (Repealed 71 of 1983 s. 4)
- `hk.cap112#s12BA`: 12BA. (Repealed 31 of 1998 s. 6)
- `hk.cap112#s15B`: 15B. (Repealed 71 of 1983 s. 13)
- `hk.cap112#s19A`: 19A. (Repealed 56 of 1993 s. 14)
- `hk.cap112#s19B`: 19B. (Repealed 56 of 1993 s. 15)
- `hk.cap112#s20`: 20. (Repealed 27 of 2018 s. 15)
- `hk.cap112#s20AG`: 20AG. (Repealed 5 of 2019 s. 5)
- `hk.cap112#s20AH`: 20AH. (Repealed 5 of 2019 s. 5)
- `hk.cap112#s20AI`: 20AI. (Repealed 5 of 2019 s. 5)
- `hk.cap112#s20AJ`: 20AJ. (Repealed 5 of 2019 s. 5)
- `hk.cap112#s20AK`: 20AK. (Repealed 5 of 2019 s. 5)
- `hk.cap112#s20AL`: 20AL. (Repealed 5 of 2019 s. 5)
- `hk.cap112#s38C`: 38C. (Repealed 19 of 1996 s. 9)
- `hk.cap112#s40A`: 40A. (Repealed 56 of 1993 s. 19)
- `hk.cap112#s42B`: 42B. (Repealed 43 of 1989 s. 14)
- `hk.cap112#s43A`: 43A. (Repealed 19 of 1991 s. 4)
- `hk.cap112#s44`: 44. (Repealed 49 of 1956 s. 33)
- `hk.cap112#s45`: 45. (Repealed 32 of 1998 s. 28)
- `hk.cap112#s46`: 46. (Repealed 12 of 1999 s. 3)
- `hk.cap112#s47`: 47. (Repealed 49 of 1956 s. 35)
- `hk.cap112#s48`: 48. (Repealed 49 of 1956 s. 35)
- `hk.cap112#s55`: 55. (Repealed 49 of 1956 s. 39)
- `hk.cap112#s58A`: 58A. (Repealed 43 of 1989 s. 18)
- `hk.cap112#s59A`: 59A. (Repealed 52 of 1993 s. 6)
- `hk.cap112#s63A`: 63A. (Repealed 12 of 1999 s. 3)
- `hk.cap112#s73`: 73. (Repealed 49 of 1956 s. 54)
- `hk.cap112#s74`: 74. (Repealed 49 of 1956 s. 54)
- `hk.cap112#s75A`: 75A. (Repealed 43 of 1989 s. 26)
- `hk.cap112#s78`: 78. (Repealed 49 of 1956 s. 59)
- `hk.cap112#s80A`: 80A. (Repealed 17 of 1989 s. 19)
- `hk.cap112#s87A`: 87A. (Repealed 76 of 1993 s. 9)
- `hk.cap112#sch15B`: Schedule 15B (Repealed 5 of 2019 s. 7)
- `hk.cap112#sch16A`: Schedule 16A (Repealed 5 of 2019 s. 10)
- `hk.cap112#sch16B`: Schedule 16B (Repealed 5 of 2019 s. 10)
- `hk.cap117#s20`: 20. (Repealed 33 of 2024 s. 5)
- `hk.cap117#s26`: 26. (Repealed 14 of 2014 s. 6)
- `hk.cap117#s29E`: 29E. (Repealed 14 of 2014 s. 25)
- `hk.cap117#s29I`: 29I. (Repealed L.N. 90 of 1999 and 44 of 1999 s. 21)

## Formula images in the text

Singapore Statutes Online prints some formulas as images; the text shows a marker where each one stood.

- `sg.ita1947`: 018b5236-94ff-4954-8e8e-b4252920efb6
- `sg.ita1947`: 01cfe7e5-ff5b-488b-b8ca-29c4b7d9cf00
- `sg.ita1947`: 02ff1d7a-c72e-4d24-972f-e2edc0a81c11
- `sg.ita1947`: 08a18b72-9e66-457c-b38f-ffc43bd93e22
- `sg.ita1947`: 0aab77a9-a08b-4248-828a-6f09113f31e5
- `sg.ita1947`: 0b2461c0-ba28-4c45-9dbd-9fb8c033f4ea
- `sg.ita1947`: 0b5471ca-d5ec-42b0-afe9-3226a39cf222
- `sg.ita1947`: 0c2dcb94-73e0-4e2d-adfb-ccb1c8de79fa
- `sg.ita1947`: 0d180d28-c924-4d58-8dca-0b2a83b66cd1
- `sg.ita1947`: 0df4e0bc-dc34-4a58-81bf-64414ba4da91
- `sg.ita1947`: 13396767-9f3a-4b40-a452-3db2b2a0b957
- `sg.ita1947`: 14a24a10-0758-49f3-8484-715766a47237
- `sg.ita1947`: 1693b6b2-4104-4b50-acfc-f5cbe7e48566
- `sg.ita1947`: 1871157a-403e-4530-8f6c-b27c9fcfb669
- `sg.ita1947`: 193f0baf-c022-414d-9d3d-698ec5606540
- `sg.ita1947`: 19d61cf4-3faf-4374-994f-f407086988da
- `sg.ita1947`: 19d63ca1-5dff-4168-96a4-f441849b7d09
- `sg.ita1947`: 1aaf5290-bef3-4e6e-994d-7b6444170862
- `sg.ita1947`: 1c515532-63cc-4133-b02b-16622a137a3f
- `sg.ita1947`: 223ff022-5c10-4ebe-9bdb-49eae9129f13
- `sg.ita1947`: 2311ddd7-115c-43fb-9665-1de507cb6107
- `sg.ita1947`: 235f4315-58a2-47e8-8781-f67ade580ef1
- `sg.ita1947`: 25ed638d-7c7a-470d-bbbe-8ab58b327890
- `sg.ita1947`: 26902e6a-75a1-4d1a-bb00-bcbdab992f7a
- `sg.ita1947`: 291eb7a3-22bb-4272-9005-082f5692cbff
- `sg.ita1947`: 31221017-e9b5-4c71-8fe0-6363b0abf540
- `sg.ita1947`: 324f0b1e-cf7a-4bac-a8a4-8878b7a5fdd0
- `sg.ita1947`: 32dd4ad0-c32e-416d-97c6-e3d537b7c6a2
- `sg.ita1947`: 344f1d86-aea0-4ee3-9823-c9e3e4fe95a6
- `sg.ita1947`: 3521424b-e92e-45ae-a9b9-351a360bc198
- `sg.ita1947`: 38589b53-09f4-423d-8ec8-7dad6dfae141
- `sg.ita1947`: 39a8881b-ad62-4632-99e1-8626bc595f7b
- `sg.ita1947`: 39c38b19-b5ee-48e4-8679-184edd108bef
- `sg.ita1947`: 3a9ae984-4b25-4b8a-b119-d2b738175a44
- `sg.ita1947`: 3b3d9c1c-b575-4663-9d35-268c787c3fab
- `sg.ita1947`: 414b5dcf-28f7-43f9-bd07-5ec5df968126
- `sg.ita1947`: 42057b1e-17e9-4803-891d-8dfd9dc6f4e3
- `sg.ita1947`: 421a1e79-8d4d-459a-a147-0da6266258e4
- `sg.ita1947`: 44c1f0fb-d5dc-4e84-a7f9-fba96550e57c
- `sg.ita1947`: 44d0098a-61fa-4f96-8651-27495ae07244
- `sg.ita1947`: 46c3af9f-6a6d-4ac1-8c60-a8d4d1730b63
- `sg.ita1947`: 4ab1b8d1-8011-42d2-9513-3493ac879680
- `sg.ita1947`: 4b510414-0761-474c-a222-b5a6a27d5027
- `sg.ita1947`: 4b59451f-a953-49d4-afad-c0304c3e50c3
- `sg.ita1947`: 4df55635-af32-42f7-a357-e78ee585a2a0
- `sg.ita1947`: 4e339a06-6076-4ecc-b14a-5d0b32dea317
- `sg.ita1947`: 4e7d4db0-b30d-43d9-a208-f23f41a1c900
- `sg.ita1947`: 4fe0ebf6-6944-4de2-acb2-068134b904a2
- `sg.ita1947`: 4fe8d1a8-eceb-4482-9e4b-e539770411a8
- `sg.ita1947`: 50561084-3208-4e1c-beee-4fe813d6d3b6
- `sg.ita1947`: 56195678-8172-4f54-993c-75245295a9e8
- `sg.ita1947`: 5645756d-3eb1-486a-acfd-5bbc7d5b73de
- `sg.ita1947`: 5a5d14da-b523-4a4d-9e1d-79efe2e39c58
- `sg.ita1947`: 5c28db4c-adda-4947-ae1c-ebbb7d1146f6
- `sg.ita1947`: 5e5818d9-acfd-4323-87fc-e988fbcfbc24
- `sg.ita1947`: 5fb9a583-64fb-4f0f-933a-f76b0182cd39
- `sg.ita1947`: 604def22-b609-4866-a8cf-db05dd821b1e
- `sg.ita1947`: 60d8c0d6-25cd-4670-9168-2466f61ab878
- `sg.ita1947`: 62c4a5db-1d97-4f66-afe5-fcaef56e0335
- `sg.ita1947`: 667e6f37-1992-4aeb-a4a4-41a2d46d7bd0
- `sg.ita1947`: 6b78f022-7e1f-434a-b7ac-66489553866c
- `sg.ita1947`: 6dd4f620-c40d-42be-9ec9-e3db2277a6b3
- `sg.ita1947`: 6f9707bc-b9d5-4225-b679-553501f55fcf
- `sg.ita1947`: 7720a2f1-0d8c-4c58-8897-4246a579baea
- `sg.ita1947`: 7774ed88-cd76-410b-bed1-edbbeef8bd32
- `sg.ita1947`: 788065a1-671f-4763-ab68-d04166c869cd
- `sg.ita1947`: 7bc60fcb-7f7f-4e7c-af0f-bd5e0464656c
- `sg.ita1947`: 83998a69-a5ce-4833-8430-719eb5cf5d5e
- `sg.ita1947`: 8596a242-b8ba-4a9e-8ad9-effe35b70b3a
- `sg.ita1947`: 895add11-e271-4ac0-9e9f-7db41e8af6a0
- `sg.ita1947`: 8be73833-d2bf-47c2-a630-0e3ec500b5a6
- `sg.ita1947`: 8d3d50a4-7ed1-4c74-afbf-79cace5236e1
- `sg.ita1947`: 8e678ad7-2a3d-4c84-8619-93242da6d66e
- `sg.ita1947`: 91301bed-6dd3-4b63-87be-34d671a55860
- `sg.ita1947`: 915e74e9-92f1-4dff-90df-1fa403ffae0c
- `sg.ita1947`: 92d5ad10-f708-4ad5-9933-5a4eba14b52d
- `sg.ita1947`: 9806a5f5-a843-491c-a6bd-edc709b88846
- `sg.ita1947`: 99c51d9c-bec0-4a8b-9c66-72103bcbbc7c
- `sg.ita1947`: 9c7677e4-5224-458e-b9b2-c3582095df30
- `sg.ita1947`: a6650fae-3a8c-4fad-9a91-fb6a2e62dcea
- `sg.ita1947`: a84b0ef3-d547-40ec-a447-b722ae69b441
- `sg.ita1947`: a91e1888-2a76-4860-a1f2-2201a9d34158
- `sg.ita1947`: aa27779c-dfb4-4734-851f-be07ad880d3f
- `sg.ita1947`: b39c4f5c-b480-48bf-986a-e85be2c77f5c
- `sg.ita1947`: b53ee4ad-756c-45db-9649-402a9df51127
- `sg.ita1947`: b56a2a04-ff75-4a43-843c-e645ea0178d4
- `sg.ita1947`: b64ceb3c-f72c-4842-b6d4-36828c7c451f
- `sg.ita1947`: b65e1197-1bb2-45cd-8b12-344fadc6be21
- `sg.ita1947`: b8af0965-fd42-46c4-99c4-97a7819a4e7c
- `sg.ita1947`: b924da7c-7c5d-48a1-a190-f192a12b4e54
- `sg.ita1947`: ba780dea-0a57-422a-b3e4-eeaebf46457f
- `sg.ita1947`: bc2c59e9-ce4a-4594-818d-ebd6b90ba3ea
- `sg.ita1947`: be331ebe-99b1-40b6-b870-4b1fd3e8d661
- `sg.ita1947`: bf6f8030-cf0e-4a93-9a4b-fe1397208aa0
- `sg.ita1947`: c1229b43-ab77-4fea-aee1-7498f946c169
- `sg.ita1947`: c18ff2ba-98ff-43db-ab1d-edefc6056e8a
- `sg.ita1947`: c1b05ef8-7ffb-4288-a748-9bd5ea778cd5
- `sg.ita1947`: c3909402-a028-4be5-9898-757a15bacf31
- `sg.ita1947`: c3c70331-7636-47eb-b056-bc5ba8c2808f
- `sg.ita1947`: c3d405e4-3980-48bd-a799-1d98460d05c4
- `sg.ita1947`: c47bf3ef-5427-4583-a900-5fb5d970473b
- `sg.ita1947`: c5c611a6-57e5-494c-9f2d-3dedd8e4b3aa
- `sg.ita1947`: c6995bb2-97a6-462e-a831-3147388757db
- `sg.ita1947`: c77d252e-57e4-460e-a21f-4a369f297bd3
- `sg.ita1947`: c7b3db5b-90e3-454b-83ab-196f89655cef
- `sg.ita1947`: ca4124b4-fbc3-4c6b-90ff-3842d5988be3
- `sg.ita1947`: cc0d3387-9c7f-4e96-b8e0-1b4ff9f676c8
- `sg.ita1947`: cdf475ed-00c8-4e8f-a3b1-f1b7a6c49b07
- `sg.ita1947`: ce1c84e6-58c7-441f-a6e7-57dc98565689
- `sg.ita1947`: cf979839-8b75-4b04-b241-168bfcf5aa7b
- `sg.ita1947`: cfc104ac-c001-419d-add0-6d98a3f6c8b1
- `sg.ita1947`: d06afe62-a2d8-485a-b8e8-0b69429f0191
- `sg.ita1947`: d09e0e28-b7d4-40fb-b54f-9efee69ad3eb
- `sg.ita1947`: d2694bc7-ec9d-4000-b53c-d9f07d204230
- `sg.ita1947`: d26b0df4-3269-4cbd-b6b9-95ee92ed807f
- `sg.ita1947`: d3717d45-92c1-4ca0-a395-2ecf1314ecc1
- `sg.ita1947`: d52b53bc-4e46-4b1b-aaf0-497860c5bb23
- `sg.ita1947`: d548ae93-f55c-4581-8771-135555401632
- `sg.ita1947`: d571e48f-5ff4-4387-94e4-38bb6b749585
- `sg.ita1947`: db315425-793e-47ab-bf1c-0bb740c5e022
- `sg.ita1947`: dc1971f0-4bfb-43d9-bfff-8114323b9529
- `sg.ita1947`: dc8715d7-4b3b-4ec0-8c93-544d7c1e5517
- `sg.ita1947`: ddcc7e6b-ca59-449f-b1cd-3d163c985324
- `sg.ita1947`: e671bfb9-fe04-4fb2-b768-81c38952c6d7
- `sg.ita1947`: eb83ed22-7e57-4171-bb6f-c325b3936850
- `sg.ita1947`: ebc9359d-47f3-4890-b5fb-971c68ab43eb
- `sg.ita1947`: efede5b2-7e54-4838-8f4f-302810cae572
- `sg.ita1947`: f309b6ab-b722-4e58-b784-a526b4cf50b0
- `sg.ita1947`: f39c35a0-70a9-454b-9111-96c378d37e2e
- `sg.ita1947`: f51fa4c9-fa91-49c3-a2a2-902a841a14ad
- `sg.ita1947`: f6bbd9bf-1e9f-4731-b80a-6d2fc351fcee
- `sg.ita1947`: f72c0506-a2cb-4715-a00c-e7f2eb6215d1
- `sg.ita1947`: f823ae92-23a4-4666-b91c-b7d51bed979e
- `sg.ita1947`: f8bb06d9-8052-498b-85c5-82225048e46a
- `sg.ita1947`: fa41bd46-4944-4c64-add6-4592b8ac0def
- `sg.ita1947`: ff14433e-bd6d-41ad-ad12-e5d214f0f3cf
- `sg.ita1947`: ff51a1bf-69ab-4bdc-82e2-5aeefd526da0
