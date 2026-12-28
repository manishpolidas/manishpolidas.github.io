// Each Gujarati calculator page must show the same figures as its English page for the same inputs, no English
// sentence in its result panel, and Copy result and the WhatsApp message in Gujarati, for the input sets of
// tests/hindi.js and tests/hindi_calc21.js (the same CASES).   node taxbachat/_src/tests/lang_gu.js
// Build first with Gujarati enabled (python3 taxbachat/_src/build.py). TB_SITE=<dir>/taxbachat tests a build made with
// TB_OUT=<dir>/taxbachat instead of the repository's own taxbachat/.
const fs = require("fs"), path = require("path"), http = require("http");
const { chromium } = require("playwright");
const EN = require("./en_cache")(__filename);   // shared English readings (off unless TB_EN_CACHE is set)
require("./clock");
const CODE = "gu", NATIVE = /[\u0A80-\u0AFF]/;
const SITE = process.env.TB_SITE ? path.resolve(process.env.TB_SITE) : path.resolve(__dirname, "../..");
const tools = JSON.parse(fs.readFileSync(path.join(SITE, "tools.json"), "utf8")).tools;
const ex = (s) => { const t = tools.find((x) => x.slug === s); return Object.entries((t && t.example) || {}).map(([k, v]) => k + "=" + encodeURIComponent(v)).join("&"); };
const CASES = {
  "old-vs-new": ["salary=1800000", "salary=600000", "salary=5500000", "", "gross=1200000", "gross=1275000&basic=500000&hra=200000&rent=300000&c80=150000", "gross=0", "gross=1275001", "gross=1275001&c80=150000", "gross=1500000&basic=600000&hra=300000&rent=0", "gross=1500000&basic=600000&nps1b=60000", "gross=1500000&basic=600000&c80=150000&nps1b=60000", "gross=800000&basic=0&hra=200000&rent=240000"],
  "income-tax-calculator": [ex("income-tax-calculator"), "salary=900000&tds=100000", "salary=3000000&tds=100", "salary=1275000", "salary=1500000&age=35", "salary=1200000&stcg111a=200000&ltcg112a=300000", "salary=6000000&biz=500000&home=200000&lrent=300000&mtax=20000&lint=100000", "salary=2500000&age=82&oth=100000&c80=150000&d80=50000", "salary=900000&year=2023-24&c80=150000", "salary=2400000&res=nr&tds=300000", "salary=60000000&tds=15000000", "salary=1275001", "salary=1600000&year=2025-26&c80=150000", "salary=0", "salary=0&tds=5000", "salary=1275001&age=82", "salary=1275001&res=nr", "salary=0&oth=500000&age=70", "salary=1500000&c80=250000&res=nr", "salary=1500000&basic=600000&nps1b=60000", "salary=1500000&basic=600000&c80=150000&nps1b=60000", "salary=1500000&basic=0&nps1b=60000"],
  "hra-calculator": [ex("hra-calculator"), "basic=600000&hra=300000&rent=360000&gross=1500000", "basic=500000&hra=0&rent=240000&gross=1200000", "basic=500000&da=50000&hra=250000&rent=300000&months=10", "basic=900000&hra=0&rent=240000", "basic=600000&hra=240000&rent=300000&city=other&salary=1200000", "basic=480000&hra=200000&rent=180000&months=7", "basic=800000&hra=320000&rent=60000&salary=1500000", "basic=600000&hra=300000&rent=200000", "basic=600000&hra=300000&rent=0", "basic=400000&hra=300000&rent=500000&city=metro", "basic=0&hra=0&rent=0", "basic=600000&hra=300000", "basic=0&hra=200000&rent=240000"],
  "in-hand-salary-calculator": [ex("in-hand-salary-calculator"), "ctc=1800000&varT=200000&state=Karnataka", "ctc=600000&regime=old", "ctc=4500000&varT=0", "ctc=1500000&state=DL", "ctc=900000&state=MH&woman=1", "ctc=0", "ctc=1275001", "ctc=1600000&rent=0", "ctc=1400000&regime=old&rent=0"],
  "march-tax-saver": [ex("march-tax-saver"), "sal=1500000&regime=old&c80=50000", "sal=1800000&regime=new", "sal=1400000&regime=old&c80=150000&basic=560000", "sal=0", "sal=1275001&regime=new", "sal=1500000&regime=old&c80=250000", "sal=1200000&regime=old&age=82&c80=200000", "sal=1500000&regime=old&basic=600000&nps=60000"],
  "advance-tax-calculator": [ex("advance-tax-calculator"), "tax=250000&tds=100000", "tax=250000&tds=250000", "tax=8000", "how=inc&salary=1800000&age=60&res=res", "tax=400000&tds=50000&p1=0&p2=20000", "tax=5000&tds=8000", "tax=0", "how=inc&salary=0", "how=inc&age=70&other=600000", "how=inc&age=82&other=1500000", "how=inc&salary=1275001", "how=inc&res=nr&other=900000", "how=inc&salary=1500000&res=nr"],
  "tds-rest-of-year-calculator": [ex("tds-rest-of-year-calculator"), "tax=120000&tds=80000", "tax=120000&tds=150000&months=3", "tax=120000&tds=120000&months=2", "tax=0&months=2", "tax=120000&tds=80000&months=0", "tax=120000&tds=150000&months=0", "tax=120000&tds=120000&months=0", "tax=120000&tds=80000&months=1", "tax=120000&tds=100000&months=3", "tax=120000&months=12", "tax=-5", "tax=100&months=13", "tax=100&months=1.5", ""],
  "tax-year-converter": [ex("tax-year-converter"), "by=date&when=2026-05-01", "by=date&when=2026-03-31", "by=date&when=1990-01-01", "by=fy&fy=2021-22", "by=fy&fy=2023-24", "by=fy&fy=2025-26", "by=fy&fy=2017-18", "by=fy&fy=1995-96", "by=fy&fy=2027-28", "by=fy&fy=abc", "by=fy&fy=", "by=date&when=", ""],
  "gratuity-calculator": [ex("gratuity-calculator"), "sector=cov&how=norm&joined=2016-01-01&left=2026-12-31&basic=30000&total=100000&rule50=1",
    "how=working&recv=500000&sal=2000000", "how=working", "sector=govt&joined=2016-01-01&left=2026-12-31", "sector=govt&joined=2016-01-01&left=2026-12-31&recv=900000",
    "joined=2016-01-01", "joined=2022-01-01&left=2021-01-01", "joined=2022-01-01&left=2026-06-30&basic=50000", "joined=2022-01-01&left=2026-08-30&basic=50000",
    "joined=2023-01-01&left=2026-06-30&basic=50000", "how=fixed&joined=2024-01-01&left=2026-06-30&basic=50000", "how=fixed&joined=2026-01-01&left=2026-06-30&basic=40000&regime=old&sal=3000000",
    "sector=not&joined=2010-01-01&left=2026-06-30&basic=50000&avg10=55000&prior=100000&recv=800000", "joined=1980-01-01&left=2026-06-30&basic=500000&sal=1500000",
    "joined=2026-06-30&left=2026-06-30&basic=500000", "how=death&joined=2026-01-01&left=2026-03-15&basic=50000", "joined=2020-01-01&left=2026-06-30",
    "joined=2010-01-01&left=2026-06-30&basic=60000&recv=3000000&prior=500000&regime=old&age=62&sal=1200000&oth=100000&ded=150000"],
  "ppf-ssy-keep-alive-checker": [ex("ppf-ssy-keep-alive-checker"), "", "ppf=1&ppf_miss=3", "ppf=1&ppf_miss=1&ssy=1&ssy_miss=1&ssy_yrs=1",
    "ssy=1&ssy_miss=1&ssy_yrs=16", "ssy=1&ssy_miss=0&ssy_yrs=16", "ppf=1&ssy=1&ssy_miss=2&ssy_yrs=16", "ssy=1&ssy_miss=1", "ssy=1&ssy_miss=5&ssy_yrs=2",
    "ssy=1&ssy_miss=16", "ssy=1&ssy_yrs=22", "ppf=1&ppf_miss=16", "ppf=1&ppf_miss=1.5", "ssy=1&ssy_miss=15&ssy_yrs=14"],
  "presumptive-tax-calculator": [ex("presumptive-tax-calculator"), "", "kind=biz", "kind=prof", "kind=veh&mo_1=",
    "kind=biz&dig=2500000&cash=500000&sal=600000&oth=50000&tds=20000", "kind=biz&dig=40000000&cash=0", "kind=biz&dig=20000000&cash=5000000",
    "kind=biz&dig=40000000&actual=3000000", "kind=biz&dig=20000000&cash=0&actual=500000", "kind=biz&dig=20000000&cash=0&actual=3000000",
    "kind=biz&dig=20000000&actual=-100000", "kind=biz&dig=5000000&actual=200000&sal=900000", "kind=biz&dig=1000000&res=nr", "kind=biz&dig=1000000&res=nr&actual=200000",
    "kind=biz&dig=3000000&cash=20000000&ded=150000&age=62", "kind=biz&dig=12000000&ded=200000&sal=1500000", "kind=biz&dig=1500000&cash=500000",
    "kind=prof&dig=4000000&cash=500000", "kind=prof&dig=8000000", "kind=prof&dig=6000000&cash=1000000&actual=2000000", "kind=prof&dig=500000&tds=60000",
    "kind=veh&vt_1=heavy&wt_1=16.2&mo_1=12&vt_2=other&mo_2=8", "kind=veh&vt_1=heavy&wt_1=10&mo_1=13", "kind=veh&vt_1=heavy&mo_1=5", "kind=veh&vt_1=other&wt_1=3",
    "kind=veh&vt_1=heavy&wt_1=40&mo_1=12&vt_2=heavy&wt_2=40&mo_2=12&vt_3=heavy&wt_3=40&mo_3=12&vt_4=heavy&wt_4=40&mo_4=12&vt_5=heavy&wt_5=40&mo_5=12&vt_6=heavy&wt_6=40&mo_6=12&sal=1200000",
    "kind=veh&vt_1=other&mo_1=12&vt_2=other&mo_2=12&vt_3=other&mo_3=12&vt_4=other&mo_4=12&vt_5=other&mo_5=12&vt_6=other&mo_6=12&vt_7=other&mo_7=12&vt_8=other&mo_8=12&vt_9=other&mo_9=12&vt_10=other&mo_10=12&vt_11=other&mo_11=12",
    "kind=veh&vt_1=other&mo_1=12&vt_2=other&mo_2=12&vt_3=other&mo_3=12&vt_4=other&mo_4=12&vt_5=other&mo_5=12&vt_6=other&mo_6=12&vt_7=other&mo_7=12&vt_8=other&mo_8=12&vt_9=other&mo_9=12&vt_10=other&mo_10=12&vt_11=other&mo_11=12&actual=900000"],
  "senior-citizen-tax-calculator": [ex("senior-citizen-tax-calculator"), "", "pen=400000", "pen=400000&age=55", "pen=400000&age=130",
    "age=68&pen=900000&bint=300000&scss=200000&ann=100000&rent=240000&ded=150000", "age=82&pen=600000&bint=80000", "age=70&bint=90000&res=nr",
    "age=70&pen=1500000&bint=200000&res=nr", "age=65&pen=500000&biz=1", "age=65&pen=1800000&bint=150000&biz=1", "age=77&pen=500000&bint=150000&same=1",
    "age=77&pen=500000&bint=150000", "age=77&pen=500000&bint=150000&rent=100000&same=1", "age=60&scss=300000", "age=90&pen=3000000&ded=200000"],
  "home-loan-tax-calculator": [ex("home-loan-tax-calculator"), "", "home=200000", "home=300000&prin=200000&salary=1800000&dedx=50000",
    "use=let&home=400000&prin=100000&rentin=240000&mtax=10000&salary=1500000", "use=let&home=600000&rentin=120000&salary=2500000",
    "use=let&home=100000&rentin=300000&salary=1200000", "use=let&rentin=100000&mtax=200000&home=100000", "home=200000&share=150", "home=200000&share=50&prin=200000&salary=2000000",
    "home=200000&purpose=fix&salary=1500000", "home=250000&late=1&salary=1500000&hrax=200000", "home=200000&pos=no&pre=300000&salary=1500000",
    "home=200000&pos=no&pre=300000&salary=1500000&hrax=100000", "home=180000&pos=2024&pre=500000&salary=1600000",
    "home=350000&first=eea&salary=2000000&dedx=100000", "home=260000&first=ee&salary=2000000", "home=150000&prin=150000&epf=100000&c80=50000&salary=1500000",
    "home=200000&prin=100000&stamp=60000&salary=3000000", "home=200000&prin=150000", "salary=1200000&home=0&prin=0"],
  "share-capital-gains-calculator": [ex("share-capital-gains-calculator"), "", "bd_1=2024-06-10&sd_1=2026-10-20&qt_1=500&bp_1=600&sp_1=1100&bc_1=300&sc_1=400&inc=2000000&regime=new", "bd_1=2026-01-10&sd_1=2026-10-20&qt_1=500&bp_1=600&sp_1=1100&inc=2000000", "bd_1=2026-01-10&sd_1=2026-10-20&qt_1=500&bp_1=1600&sp_1=1100&inc=2000000", "bd_1=2020-01-10&sd_1=2026-10-20&qt_1=500&bp_1=600&sp_1=1100&ty_1=unlisted&inc=2000000", "bd_1=2025-01-10&sd_1=2026-10-20&qt_1=500&bp_1=600&sp_1=1100&ty_1=unlisted&inc=2000000", "bd_1=2020-01-10&sd_1=2026-10-20&qt_1=500&bp_1=600&sp_1=1100&ty_1=offmkt&inc=2000000", "bd_1=2015-01-10&sd_1=2026-10-20&qt_1=500&bp_1=100&sp_1=1100&inc=2000000", "bd_1=2015-01-10&sd_1=2026-10-20&qt_1=500&bp_1=100&sp_1=1100&fm_1=500&inc=2000000&how=inherited", "bd_1=2024-06-10&sd_1=2026-10-20&qt_1=500&bp_1=600&sp_1=1100&bd_2=2024-06-10&sd_2=2027-04-20&qt_2=5&bp_2=6&sp_2=11", "bd_1=2024-06-10&sd_1=2024-07-20&qt_1=500&bp_1=600&sp_1=1100", "bd_1=2024-06-10&sd_1=2024-05-20&qt_1=500&bp_1=600&sp_1=1100", "bd_1=2024-06-10&qt_1=500&bp_1=600", "qt_1=5", "bd_1=2024-06-10&sd_1=2026-10-20&qt_1=50&bp_1=600&sp_1=1100&inc=200000", "bd_1=2024-06-10&sd_1=2026-10-20&qt_1=50&bp_1=600&sp_1=1100&inc=2000000", "bd_1=2024-06-10&sd_1=2026-10-20&qt_1=50&bp_1=600&sp_1=1100&inc=2000000&oth_lt=200000&oth_st=50000&bf_lt=10000&bf_st=20000", "bd_1=2024-06-10&sd_1=2026-10-20&qt_1=50&bp_1=1600&sp_1=1100&inc=2000000&bf_lt=10000&bf_st=20000", "bd_1=2026-02-10&sd_1=2026-12-25&qt_1=500&bp_1=600&sp_1=1100&inc=2000000", "bd_1=2026-02-10&sd_1=2027-02-09&qt_1=500&bp_1=600&sp_1=1100&inc=2000000", "bd_1=2024-06-10&sd_1=2027-05-20&qt_1=500&bp_1=600&sp_1=1100&inc=2000000", "bd_1=2024-06-10&sd_1=2026-10-20&qt_1=500&bp_1=600&sp_1=600&inc=2000000", "bd_1=2024-06-10&sd_1=2026-10-20&qt_1=50&bp_1=600&sp_1=1100&inc=2000000&regime=old&age=70&res=nr", "bd_1=2015-01-10&sd_1=2026-10-20&qt_1=500&bp_1=100&sp_1=1100&fm_1=500&inc=2000000&how=inherited&bd_2=2026-02-10&sd_2=2027-02-09&qt_2=5&bp_2=600&sp_2=1100&bc_2=20"],
  "crypto-tax-calculator": [ex("crypto-tax-calculator"), "", "buy_1=100000&sell_1=150000&buy_2=200000&sell_2=150000&salary=1500000", "buy_1=100000&sell_1=50000", "buy_1=100000&sell_1=150000&bfee_1=500&sfee_1=300&stake=40000&gifts=80000&salary=1500000", "gifts=30000", "stake=30000&salary=1500000", "gifts=30000&stake=1000", "buy_1=100000&sell_1=150000&gifts=30000&tds=5000&thr=10000", "buy_1=100000&sell_1=101000&tds=50000", "buy_1=10000&sell_1=20000", "buy_1=100000&sell_1=150000&salary=60000000&regime=old&age=82&ded=150000"],
  "rental-income-tax-calculator": [ex("rental-income-tax-calculator"), "", "rent=30000&mtax=20000&int=200000&salary=1500000&months=12", "rent=30000&mtax=20000&int=600000&salary=1500000", "rent=30000&mtax=20000&int=900000&salary=1500000&regime=old", "rent=30000&int=900000", "rent=30000", "rent=60000&tenant=co&salary=1500000", "rent=60000&int=900000&salary=1500000", "rent=30000&months=9&exp=40000&salary=1500000", "rent=30000&months=9&salary=1500000", "rent=30000&exp=40000&salary=1500000", "rent=30000&exp=40000&salary=1500000&rent=60000", "rent=30000&share=50&mtax=20000&int=200000&prey=2&pre=500000&bf=50000&unreal=10000&salary=1500000", "rent=30000&share=150", "rent=30000&months=13", "rent=30000&unreal=900000", "int=200000", "rent=10000&int=100000&salary=100000", "rent=30000&months=11&salary=1500000&int=500000&tenant=co&rent=70000", "rent=30000&months=0&exp=10000&salary=1000000", "rent=20000&salary=1275000"],
  "swp-tax-calculator": [ex("swp-tax-calculator"), "", "cp=1000000", "cp=1000000&bd=2024-04-01", "cp=1000000&bd=2017-01-01&wd=10000&yrs=5",
    "cp=1000000&bd=2024-04-01&wd=10000&yrs=5&pm=sip", "cp=1000000&bd=2022-04-01&wd=10000&yrs=5&pm=sip&sm=12&sd=2022-06-01",
    "cp=1000000&bd=2024-04-01&wd=10000&yrs=50&ret=60&sd=2026-04-01", "cp=1000000&bd=2022-04-01&wd=10000&yrs=5&sd=2024-05-01",
    "cp=1000000&bd=2026-01-01&wd=20000&yrs=3&ty=eq&sd=2026-02-01&ret=12", "cp=1000000&bd=2026-01-01&wd=20000&yrs=3&ty=other&sd=2026-02-01&ret=12",
    "cp=1000000&bd=2024-01-01&wd=20000&yrs=3&ty=debt&sd=2026-02-01&ret=8&fdr=7", "cp=5000000&bd=2020-04-01&wd=400000&yrs=2&ty=eq&sd=2026-04-01&ret=15&inc=0&fdr=7",
    "cp=1000000&bd=2024-04-01&wd=10000&yrs=5&ret=0&sd=2026-04-01", "cp=1000000&bd=2024-04-01&wd=300000&yrs=5&ret=10&sd=2026-04-01&fdr=6",
    "cp=1000000&bd=2024-04-01&wd=10000&yrs=0.05&sd=2026-04-01", "cp=3000000&bd=2023-04-01&wd=50000&yrs=6&ret=12&sd=2026-05-15&inc=2500000&regime=old&age=65&res=nr&fdr=7.5",
    "cp=1200000&bd=2022-04-01&wd=15000&yrs=4&pm=sip&sm=24&sd=2026-06-01&ty=other&fdr=7"],
  "tds-late-interest-fee-calculator": [ex("tds-late-interest-fee-calculator"), "", "amt=50000", "amt=50000&due_on=2025-06-10&paid_on=2026-10-20",
    "amt=50000&due_on=2026-06-10&st=late&paid_on=2026-10-20", "amt=50000&due_on=2026-06-10&st=late&ded_on=2026-05-05&paid_on=2026-10-20",
    "amt=50000&due_on=2026-06-10&st=late&ded_on=2026-08-05", "amt=50000&due_on=2026-06-10&st=late&ded_on=2026-08-05&paid_on=2026-07-20",
    "amt=50000&due_on=2026-06-10&st=none&paid_on=2026-05-20", "amt=50000&due_on=2026-06-10&st=time&paid_on=2026-07-05&filed=2026-07-20",
    "amt=50000&due_on=2026-06-10&st=time&paid_on=2026-07-05", "amt=50000&due_on=2026-06-10&st=time&paid_on=2026-09-05&filed=2026-08-20",
    "amt=50000&due_on=2026-06-10&st=none&paid_on=2026-10-20", "amt=50000&due_on=2026-06-10&st=none&paid_on=2026-10-20&payee=2026-07-30&filed=2026-12-31",
    "amt=50050&due_on=2026-04-30&st=late&ded_on=2026-05-30&paid_on=2026-07-10&form=141&filed=2026-07-20&mc=date",
    "amt=5000&due_on=2027-03-10&st=late&ded_on=2027-03-15&paid_on=2027-05-20&form=138&filed=2028-01-20&whole=2000",
    "amt=5000&due_on=2026-06-10&st=late&ded_on=2026-08-05&paid_on=2026-10-20&ret_due=2026-11-15&filed=2026-11-25&whole=90000",
    "amt=50000&due_on=2026-05-31&st=late&ded_on=2026-06-01&paid_on=2026-06-05&form=144", "amt=50000&due_on=2026-05-31&st=late&ded_on=2026-06-01&paid_on=2026-06-05&mc=date"],
  "business-structure-tax-comparison": [ex("business-structure-tax-comparison"), "", "pr=3000000&own=1", "pr=3000000&own=1&turn=20000000&cash=1000000",
    "pr=600000&own=1&turn=5000000&kind=prof", "pr=3000000&own=1&turn=400000000", "pr=300000&own=1&turn=20000000", "pr=3000000&own=1&turn=2000000",
    "pr=3000000&own=2&cap=1000000&ir=15", "pr=300000&own=2&cap=5000000&ir=12", "pr=3000000&own=2&rem=5000000", "pr=200000&own=2&rem=300000",
    "pr=3000000&own=2&csal=5000000", "pr=3000000&own=2&csal=1000000", "pr=3000000&own=2&pay=none", "pr=3000000&own=1&pay=none",
    "pr=30000000&own=3&oth=500000&ded=150000&age=65", "pr=150000000&own=2", "pr=1000000&own=1&turn=20000000&kind=biz&cash=19000000"],
  // tests/hindi_calc21.js (hi-expansion calc21)
  "property-purchase-tds-calculator": [ex("property-purchase-tds-calculator"), "", "price=4000000", "price=4900000&sdv=5200000",
    "price=4900000&sdv=4000000", "price=6000000&sdv=5500000", "land=agri&price=7500000", "res=nri&price=7500000",
    "price=8000000&bs_1=50&bs_2=50", "price=8000000&bs_1=30&bs_2=30&am_1=4000000&dt_1=2026-06-15&am_2=4000000&dt_2=2027-03-20",
    "price=7500000&ss_1=60&ss_2=40&sp_2=n&am_1=2500000&dt_1=2026-12-10&am_2=5000000&dt_2=2027-01-31",
    "price=7500000&am_1=1000000&am_2=2000000", "price=6000000&sdv=600000000&am_1=100000&dt_1=2026-05-01",
    "price=9000000&sdv=12000000&bs_1=40&bs_2=60&ss_1=50&ss_2=50&sp_1=n&am_1=3000000&dt_1=2026-04-05&am_2=6000000&dt_2=2026-09-30"],
  // ---- round-64 penalty-and-waiver-calculator
  "penalty-and-waiver-calculator": [ex("penalty-and-waiver-calculator"), "", "yr=2026-27&kind=under&got=2026-12-10&inc=1400000&ass=2000000", "yr=2026-27&kind=g&got=2026-12-10&inc=1400000&ass=2000000", "yr=2026-27&kind=mis&got=2026-12-10&inc=1400000&ass=2000000&app=yes", "yr=2026-27&kind=mis&got=2026-12-10&inc=1400000&ass=2000000&paid=no", "yr=2026-27&kind=mis&got=2026-10-15&inc=1400000&ass=2000000", "yr=2025-26&kind=mis&got=2026-02-10&inc=1000000&ass=1500000&rg=old", "yr=2025-26&kind=g&inc=1000000&ass=1500000&rg=old", "yr=2024-25&kind=under&got=2026-12-20&inc=900000&ass=1300000", "yr=2026-27&kind=under&ret=no&ass=1000000&rg=old", "inc=1500000&ass=1500000"]
};
// Every built Gujarati calculator page needs at least one input set above.
const LDIR = path.join(SITE, CODE);
{
  const missing = fs.readdirSync(LDIR).filter((d) => fs.existsSync(path.join(LDIR, d, "index.html")) && !CASES[d] && !fs.existsSync(path.join(__dirname, "i18n_cases_" + d + ".json")) && !fs.existsSync(path.join(__dirname, "i18n_cases_" + d.replace(/-/g, "_") + ".json")));
  if (missing.length) { console.log("FAIL: Gujarati page(s) with no CASES entry: " + missing.join(", ")); process.exit(1); }
  const absent = Object.keys(CASES).filter((d) => !fs.existsSync(path.join(LDIR, d, "index.html")));
  if (absent.length) { console.log("FAIL: Gujarati page(s) not built (coverage under 0.97?): " + absent.join(", ")); process.exit(1); }
}
const MENU_EN = ["Tax breaks", "Tax calendar", "Ask a question", "Tax myths", "Tax quiz", "Your home", "Home loan",
  "Tax breaks by state", "Ask TaxBachat"];
{
  const bad = [];
  const js = fs.readFileSync(path.join(SITE, "assets/i18n/" + CODE + ".js"), "utf8");
  if (!js.includes('"code":"' + CODE + '"') || !js.includes('"Tax calendar":"ટેક્સ કેલેન્ડર"')) bad.push("assets/i18n/gu.js has no Gujarati table");
  for (const d of fs.readdirSync(LDIR)) {
    const f = path.join(LDIR, d, "index.html");
    if (!fs.existsSync(f)) continue;
    const h = fs.readFileSync(f, "utf8");
    if (h.length > 100 * 1024) bad.push(d + ": " + h.length + " bytes (over 100 KB)");
    // System fonts for the script: no font from another host, and no font file but the site's own Latin Barlow.
    if (/<link(?![^>]*rel="(?:canonical|alternate)")[^>]+href="https?:\/\/(?!manishpolidas\.github\.io)/.test(h) || [...h.matchAll(/[\w-]+\.woff2?/g)].some((m) => !/^barlow-(condensed-)?latin-/.test(m[0]))) bad.push(d + ": loads a web font or an external file");
    if (!/<script src="[^"]*assets\/i18n\/gu\.js\?v=[0-9a-f]+" defer><\/script>(?:<script src="[^"]*assets\/i18n\/gu\/[\w-]+\.js\?v=[0-9a-f]+" defer><\/script>)?<script src="[^"]*assets\/i18n\.js\?v=[0-9a-f]+" defer>/.test(h)) bad.push(d + ": does not load assets/i18n/gu.js then assets/i18n.js");
    if (/[\u0AE6-\u0AEF]/.test(h)) bad.push(d + ": Gujarati digits in the page (Latin digits only)");
    const text = new Set(h.replace(/<(script|style|noscript)\b[\s\S]*?<\/\1>/g, "").split(/<[^>]*>/).map((t) => t.trim()));
    const left = MENU_EN.filter((t) => text.has(t));
    if (left.length) bad.push(d + ": English labels left: " + left.join(", "));
  }
  if (bad.length) { console.log("FAIL: built Gujarati pages\n  " + bad.join("\n  ")); process.exit(1); }
}
// Words that may stay Latin inside Gujarati text: terms, forms and abbreviations the site keeps in English.
const OK = /\b(80[A-Z]{1,6}|TDS|TCS|HRA|PF|NPS|CTC|DA|EPF|PPF|ELSS|LTA|PAN|FD|RD|UPI|AIS|ITR|CSV|PDF|Excel|WhatsApp|Form|TaxBachat|SIP|lakh|crore)\b/g;
const nums = (s) => (s.match(/[−-]?₹\d(?:[\d,]*\d)?(?:\.\d+)?|\d+(?:\.\d+)?%?/g) || []).sort().join(" ");
const english = (t) => /[A-Za-z]{4,}/.test(t.replace(/https?:\/\/\S+/g, "").replace(OK, "").replace(/\([^)]*\)/g, "")) && !NATIVE.test(t);
const TYPES = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".json": "application/json", ".svg": "image/svg+xml", ".woff2": "font/woff2" };
function serve() {
  const ROOT = path.dirname(SITE);
  return new Promise((done) => {
    const srv = http.createServer((req, res) => {
      const p = decodeURIComponent(new URL(req.url, "http://x").pathname);
      let f = path.join(ROOT, p);
      if (!f.startsWith(ROOT)) { res.writeHead(403); return res.end(); }
      if (p.endsWith("/")) f = path.join(f, "index.html");
      fs.readFile(f, (err, buf) => {
        if (err) { res.writeHead(404); return res.end("not found"); }
        res.writeHead(200, { "content-type": TYPES[path.extname(f)] || "application/octet-stream" }); res.end(buf);
      });
    });
    srv.listen(0, "127.0.0.1", () => done({ srv, base: "http://127.0.0.1:" + srv.address().port + "/" + path.basename(SITE) + "/" }));
  });
}

(async () => {
  const { srv, base } = await serve();
  const browser = await chromium.launch();
  let fail = 0, n = 0;
  const only = process.argv[2];
  for (const [slug, qs] of Object.entries(CASES)) {
    if (only && slug !== only) continue;
    for (const q of qs) {
      const res = {};
      for (const [k, rel] of [["en", slug + "/"], [CODE, CODE + "/" + slug + "/"]]) {
        if (k === "en" && (res.en = EN.get(slug, q))) continue;
        const p = await browser.newPage();
        const errs = [];
        p.on("pageerror", (e) => errs.push(e.message));
        await p.addInitScript(() => { window.__sent = {}; });
        await p.goto(base + rel + (q ? "?" + q : ""));
        await p.waitForTimeout(400);
        res[k] = await p.evaluate(async () => {
          const o = document.querySelector(".calc .out, #tout, .out");
          const nodes = [], w = document.createTreeWalker(o, NodeFilter.SHOW_TEXT);
          for (let t; (t = w.nextNode());) if (!t.parentElement.closest("script,style,noscript,[lang^=en]")) nodes.push(t.nodeValue.trim());
          const c = o.cloneNode(true);
          [...c.children].filter((x) => x.matches("p.small:not([id])")).forEach((x) => x.remove());
          c.querySelectorAll("[data-en-only]").forEach((x) => x.remove());   // a box shown on the English page only
          document.body.appendChild(c);
          const text = c.innerText;
          c.remove();
          // Copy result and WhatsApp: capture what they would send.
          const sent = {};
          if (window.TB) { TB.copyText = (s) => { sent.copy = s; }; TB.whatsapp = (s) => { sent.wa = s; }; }
          for (const [id, key] of [["tcopy", "copy"], ["twa", "wa"]]) { const b = document.getElementById(id); if (b) b.click(); }
          return { text, nodes: nodes.filter(Boolean), sent };
        });
        res[k].errs = errs;
        if (k === "en") EN.put(slug, q, res.en);
        await p.close();
      }
      n++;
      const bad = [], L = res[CODE];
      if (res.en.errs.length || L.errs.length) bad.push("script errors: " + L.errs.concat(res.en.errs).join("; "));
      const a = nums(res.en.text.replace(/\d{4}-\d{2}/g, "")), b = nums(L.text.replace(/\d{4}-\d{2}/g, ""));
      if (a !== b) bad.push("figures differ\n  en: " + a.slice(0, 900) + "\n  gu: " + b.slice(0, 900));
      const left = L.nodes.filter(english);
      if (left.length) bad.push("English left in the result: " + left.slice(0, 4).join(" | "));
      for (const key of ["copy", "wa"]) {
        const s = L.sent[key];
        if (!s) continue;
        const lines = s.split(/\n/).map((x) => x.trim()).filter(Boolean).filter(english);
        if (lines.length) bad.push((key === "copy" ? "Copy result" : "WhatsApp") + " text in English: " + lines.slice(0, 3).join(" | "));
        if (key === "wa" && !/\/gu\//.test(s)) bad.push("WhatsApp link is not to the Gujarati page");
        const e = res.en.sent[key];
        if (e && nums(e.replace(/https?:\/\/\S+/g, "").replace(/\d{4}-\d{2}/g, "")) !== nums(s.replace(/https?:\/\/\S+/g, "").replace(/\d{4}-\d{2}/g, "")))
          bad.push((key === "copy" ? "Copy result" : "WhatsApp") + " figures differ from English");
      }
      if (bad.length) { fail++; console.log("FAIL gu/" + slug + "/ ?" + q + "\n  " + bad.join("\n  ")); }
    }
  }
  for (const slug of Object.keys(CASES)) {
    if (only && slug !== only) continue;
    const p = await browser.newPage();
    await p.goto(base + CODE + "/" + slug + "/");
    await p.waitForTimeout(500);
    const c = await p.evaluate(() => ({ lang: document.documentElement.lang, menu: document.querySelector("details.menu summary").textContent,
      foot: document.querySelector("footer > .w > p").textContent, priv: document.querySelector("footer .tb-priv").textContent,
      links: [...document.querySelectorAll(".mp a, .mp b, footer nav.sitemap a, footer nav.sitemap h2")].map((a) => a.textContent.trim()) }));
    n++;
    const bad = [];
    if (c.lang !== CODE) bad.push("html lang is " + c.lang);
    if (!NATIVE.test(c.menu) || !NATIVE.test(c.foot) || !NATIVE.test(c.priv)) bad.push("header or footer not in Gujarati: " + c.menu + " | " + c.foot.slice(0, 40) + " | " + c.priv.slice(0, 40));
    const en = c.links.filter((t) => MENU_EN.includes(t));
    if (en.length || !c.links.some((t) => NATIVE.test(t))) bad.push("menu or footer links in English: " + en.join(", "));
    if (bad.length) { fail++; console.log("FAIL gu/" + slug + "/ chrome\n  " + bad.join("\n  ")); }
    await p.close();
  }
  await browser.close(); srv.close();
  console.log(n + " input sets checked, " + fail + " failed");
  process.exit(fail ? 1 : 0);
})();
