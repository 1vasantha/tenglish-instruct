# -*- coding: utf-8 -*-
"""Hand-written seed examples for Tenglish-Instruct (Telugu in Roman script mixed with English).

Each entry: (task, instruction, input, output, answer)
`answer` is a short gold string used for exact-match scoring (classify / reasoning), else "".
"""

T_EN2TG = "Translate this English sentence into natural Tenglish (Telugu written in English letters, mixed with English words)."
T_TG2EN = "Translate this Tenglish sentence into plain English."

TRANSLATE = [
    (T_EN2TG, "Please send me the report by evening.", "Evening lopu report naaku pampinchandi."),
    (T_EN2TG, "I'm running late, start the meeting without me.", "Nenu late avutunnanu, naa lekunda meeting start cheseyandi."),
    (T_EN2TG, "The train is delayed by one hour.", "Train oka ganta delay ayindi."),
    (T_EN2TG, "Can you help me fill this form?", "Ee form fill cheyadam lo naaku help chestara?"),
    (T_EN2TG, "What time does the shop open?", "Shop eppudu open chestaru?"),
    (T_EN2TG, "I don't understand this question.", "Naaku ee question ardham kaaledu."),
    (T_EN2TG, "Let's have lunch together tomorrow.", "Repu manam kalisi lunch cheddam."),
    (T_EN2TG, "Where is the nearest bus stop?", "Daggarlo unna bus stop ekkada undi?"),
    (T_EN2TG, "My exam is next week and I'm nervous.", "Naa exam vachche week lo undi, naaku konchem nervous ga undi."),
    (T_EN2TG, "Please keep your phone on silent.", "Dayachesi mee phone ni silent lo pettandi."),
    (T_TG2EN, "Bus miss ayyanu, so auto lo vellanu.", "I missed the bus, so I went by auto."),
    (T_TG2EN, "Ee week lo naaku chala work undi, free ga ledu.", "I have a lot of work this week, so I'm not free."),
    (T_TG2EN, "Rent ee nela 5th lopu ivvali.", "The rent must be paid by the 5th of this month."),
    (T_TG2EN, "Phone charge ayipoyindi, call cheyyaleka poyanu.", "My phone ran out of charge, so I couldn't make the call."),
    (T_TG2EN, "Doctor appointment repu ki fix chesanu.", "I have fixed the doctor's appointment for tomorrow."),
    (T_TG2EN, "Mee intlo andaru bagunnara?", "Is everyone at your home doing well?"),
]

Q = "Answer this question in simple Tenglish."
QA = [
    (Q, "UPI ante enti? Simple ga cheppu.",
     "UPI ante Unified Payments Interface. Mee bank account nunchi mobile tho direct ga dabbulu pampadam, theesukovadam. Phone number leda UPI ID tho payment chestaru, cash avasaram undadu."),
    (Q, "Fixed deposit ante enti?",
     "Fixed deposit (FD) ante bank lo konni rojulu leda samvatsaralu kosam dabbulu pettadam. Aa time varaku dabbulu theeyakapothe, bank fixed interest istundi. Savings account kante interest konchem ekkuva untundi."),
    (Q, "Compound interest ante enti? Oka example ivvu.",
     "Compound interest ante asalu meeda mathrame kaakunda, ippativaraku vachina interest meeda kooda interest raavadam. Example: ₹10,000 ni 10% ki 2 years pedithe, 1st year ₹11,000 avutundi, 2nd year ₹12,100 avutundi."),
    (Q, "Email lo CC, BCC difference enti?",
     "CC lo unna vallaki mail vellutundi, and migilina andariki aa CC list kanipistundi. BCC lo unna vallaki kooda mail vellutundi, kani vere vallaki aa BCC names kanipinchavu."),
    (Q, "Strong password ela pettali?",
     "Kanisam 12 characters undali. Capital, small letters, numbers, symbols kalipi pettandi. Mee peru, birthday laanti vi vaddu. Prathi account ki vere password vaduthe manchidi, password manager use cheyochu."),
    (Q, "Photosynthesis ante enti?",
     "Photosynthesis ante mokkalu sunlight, neellu, carbon dioxide tho tama aaharam (glucose) thayaru chesukune process. Ee process lo oxygen kooda bayataku vastundi, adi manam peelchukuntam."),
    (Q, "Wi-Fi router restart cheste speed enduku perugutundi?",
     "Restart chesthe router memory clear avutundi, chinna chinna errors poyi connection fresh ga set avutundi. Anduke speed konchem improve avvochu. Inka slow ga unte, ISP ki complaint cheyandi."),
    (Q, "Ugadi pandaga prathyekatha enti?",
     "Ugadi Telugu vaari kotha samvatsaram. Aa roju Ugadi pachadi chestaru, andulo aaru ruchulu untayi: theepi, pulupu, uppu, karam, chedu, vagaru. Jeevitham lo anni anubhavalu untayi ani adi cheptundi."),
    (Q, "Vitamin D ekkuva ga ela vastundi?",
     "Udayam ela ghantala ennikalu (early morning sunlight) manchidi. Egg yolk, chepalu, fortified milk lo kooda untundi. Lopam undemo ani anumanam unte, doctor ni adigi blood test cheyinchukondi."),
    (Q, "Aadhaar ni PAN tho link ela cheyali?",
     "Income Tax e-filing official website lo 'Link Aadhaar' option untundi. PAN number, Aadhaar number enter chesi, OTP tho verify cheyali. Fees, last date maaruthu untayi, so official site lo check cheyandi."),
    (Q, "Monsoon ante enti?",
     "Monsoon ante seasonal gaalulu. Samudram nunchi bhoomi vaipu gaalulu vachi, ekkuva varsham istayi. India lo June nunchi September varaku south-west monsoon untundi, vyavasayaniki chala mukhyam."),
    (Q, "Fresher resume lo em undali?",
     "Peru, phone, email, oka chinna objective, education details, projects, skills, and internships unte avi rayandi. Resume 1 page lo undali, spelling mistakes lekunda chusukondi, and PDF ga pampandi."),
]

R_CASUAL = "Rewrite this Tenglish message so that it sounds polite and respectful."
R_FRIEND = "Rewrite this English sentence as a casual Tenglish message to a friend."
R_FORMAL = "Rewrite this Tenglish message as formal, polite English."
REWRITE = [
    (R_CASUAL, "Nuvvu ippude ee file pampu ra.", "Meeru dayachesi ee file ni ippude pampagalara?"),
    (R_CASUAL, "Repu leave kavali, ivvu.", "Namaskaram sir, naaku repu leave kavali. Dayachesi anumathi ivvagalara?"),
    (R_CASUAL, "Nee phone konchem ivvu, call cheyali.", "Meeru konchem mee phone ivvagalara? Oka call cheyali."),
    (R_CASUAL, "Inka pani ayyada? Chala late ayindi.", "Pani inka ayyindaa? Chala late ayyindi, konchem tvaraga cheyagalara?"),
    (R_FRIEND, "Kindly confirm your attendance for tomorrow's meeting.", "Repu meeting ki vastunnava leda? Confirm cheyyi."),
    (R_FRIEND, "I apologize for the delay in my response.", "Reply ivvadam lo late ayyindi, sorry ra."),
    (R_FRIEND, "Could you please lower the volume?", "Konchem volume thaggistava?"),
    (R_FRIEND, "Thank you for your help yesterday.", "Ninna chesina help ki thanks ra."),
    (R_FORMAL, "Sir, repu nenu office ki raalenu, fever ga undi.", "Sir, I will not be able to come to the office tomorrow as I have a fever."),
    (R_FORMAL, "Mee order ee roju dispatch ayyindi, repu varaku vastundi.", "Your order has been dispatched today and will arrive by tomorrow."),
]

S = "Summarize this Tenglish paragraph in 1-2 short Tenglish sentences."
SUMMARIZE = [
    (S, "Hyderabad lo ee roju udayam nunchi varsham padutundi. Chala chotla road meeda neellu nilichi traffic jam ayindi. Office ki velle vallu ibbandi paddaru. Weather department prakaram repu kooda varsham undochu.",
     "Hyderabad lo varsham valla roads meeda neellu nilichi traffic jam ayindi. Repu kooda varsham undochu ani weather department chepthundi."),
    (S, "Maa college lo vachche nela 10th nunchi annual fest jaruguthundi. Dance, music, and coding competitions untayi. Registration kosam students ee Friday lopu peru ivvali. Winners ki cash prizes kooda istaru.",
     "College annual fest vachche nela 10th nunchi start avutundi, competitions untayi. Ee Friday lopu register cheskovali, winners ki cash prizes untayi."),
    (S, "Naa phone battery chala twaraga ayipotundi. Settings lo chusthe oka app background lo ekkuva power vaduthundi ani telisindi. Aa app ni uninstall chesaka battery bagane untundi.",
     "Oka app background lo ekkuva battery vadadam valla phone twaraga charge ayipoyindi. Aa app uninstall chesthe problem poyindi."),
    (S, "Ee roju bank lo savings account open cheyadaniki velanu. Aadhaar, PAN, and passport size photo teesukelli, form fill chesanu. Staff verify chesi, nalugu rojullo passbook vastundi annaru.",
     "Aadhaar, PAN, photo tho bank lo savings account kosam apply chesanu. Nalugu rojullo passbook vastundi ani cheppaaru."),
    (S, "Mee veedhi lo repu udayam 9 nunchi 1 varaku power cut untundi, ela ante transformer maintenance pani undi. Andaru mundu ga mobiles charge cheskondi, water kooda store cheskondi.",
     "Repu udayam 9 nunchi 1 varaku transformer maintenance valla power cut untundi. Mundu ga phones charge chesi, water store cheskondi."),
    (S, "Maa team lo project deadline ee Monday. Ippatiki 70% pani ayyindi. Testing and documentation migilipoyayi. Weekend lo andaru kalisi pani chesi complete cheddam ani decide chesam.",
     "Project deadline Monday, 70% ayyindi, testing and documentation migilindi. Weekend lo team antha kalisi complete chestam."),
    (S, "Ammamma intiki Sankranti ki vellanu. Akkada ghee tho chesina arisalu, sakinalu, and pindi vantalu chala bagunnayi. Pillalu ganga pathangulu egarevesaru, evening varaku andaru kalisi nav vesukuntu enjoy chesam.",
     "Sankranti ki ammamma intlo pindi vantalu tinnam, pathangulu egarevesam. Andaru kalisi chala enjoy chesam."),
    (S, "Online lo oka laptop order chesanu. Delivery 3 rojulu antey 9 rojulu pattindi. Box kooda dent ayyi vachindi. Customer care ki call chesthe replacement istam annaru kani date cheppaledu.",
     "Laptop delivery chala late ayyindi, box kooda dent ayyi vachindi. Replacement istam annaru kani date cheppaledu."),
]

C_SENT = 'Classify the sentiment of this message as positive, negative or neutral. Reply only with JSON like {"sentiment": "..."}.'
C_INT = ('Pick the customer intent from: order_tracking, refund_status, cancel_service, login_issue, other. '
         'Reply only with JSON like {"intent": "..."}.')
CLASSIFY = [
    (C_SENT, "Ee product chala bagundi, paisa vasool!", "sentiment", "positive"),
    (C_SENT, "Delivery 10 rojulu pattindi, packing kooda baledu.", "sentiment", "negative"),
    (C_SENT, "Movie first half bagundi kani second half chala boring ga undi.", "sentiment", "negative"),
    (C_SENT, "Nenu ee roju 5 ki office nunchi bayalderanu.", "sentiment", "neutral"),
    (C_SENT, "Staff behaviour super, food kooda tasty ga undi.", "sentiment", "positive"),
    (C_SENT, "Repu bank open ga untundi, work days lo timing 10 to 4.", "sentiment", "neutral"),
    (C_INT, "Naa order ekkada undo konchem cheppandi.", "intent", "order_tracking"),
    (C_INT, "Refund petti 8 rojulu ayyindi, inka dabbulu raaledu.", "intent", "refund_status"),
    (C_INT, "Nenu ee connection cancel cheyalani anukuntunnanu.", "intent", "cancel_service"),
    (C_INT, "Mee app lo login avvatledu, OTP raavatledu.", "intent", "login_issue"),
    (C_INT, "Mee shop timings enti?", "intent", "other"),
    (C_INT, "Package ippudu entha daggara undi? Tracking link pani cheyyatledu.", "intent", "order_tracking"),
]

RS = ("Solve this everyday problem step by step in Tenglish. "
      "End with a last line in the form 'Final answer: <value>'.")
REASONING = [
    (RS, "Naa daggara ₹500 undi. Rice kg ki ₹120, 2 kg konnanu. Migilindi entha?",
     "Step 1: 2 kg rice kharchu = 2 × 120 = ₹240.\nStep 2: Migilina dabbulu = 500 − 240 = ₹260.\nFinal answer: ₹260", "260"),
    (RS, "Oka shop lo pen ₹15. 12 pens konte entha avutundi?",
     "Step 1: Pen price ₹15, pens 12.\nStep 2: Total = 15 × 12 = ₹180.\nFinal answer: ₹180", "180"),
    (RS, "Train 3:15 ki. Nenu 2:30 ki station ki vachanu. Entha time wait cheyali?",
     "Step 1: 2:30 nunchi 3:00 varaku 30 nimishalu.\nStep 2: 3:00 nunchi 3:15 varaku inka 15 nimishalu.\nStep 3: Total = 30 + 15 = 45 nimishalu.\nFinal answer: 45 minutes", "45"),
    (RS, "Bike petrol litre ₹100. 5 litres petrol kotinchthe entha avutundi?",
     "Step 1: Litre ki ₹100, litres 5.\nStep 2: Total = 100 × 5 = ₹500.\nFinal answer: ₹500", "500"),
    (RS, "4 mandi oka pani 6 rojullo chestaru. Ade pani 3 mandi chesthe entha rojulu padatayi?",
     "Step 1: Total pani = 4 × 6 = 24 person-days.\nStep 2: 3 mandi ki = 24 ÷ 3 = 8 rojulu.\nFinal answer: 8 days", "8"),
    (RS, "Class lo 40 mandi students unnaru. Andulo 60% ammayilu. Abbayilu entha mandi?",
     "Step 1: Ammayilu = 40 × 60 ÷ 100 = 24.\nStep 2: Abbayilu = 40 − 24 = 16.\nFinal answer: 16", "16"),
    (RS, "₹2500 shirt meeda 20% discount undi. Final price entha?",
     "Step 1: Discount = 2500 × 20 ÷ 100 = ₹500.\nStep 2: Final price = 2500 − 500 = ₹2000.\nFinal answer: ₹2000", "2000"),
    (RS, "Nenu raatri 10:30 ki padukuni 8 gantalu nidrapothe, udayam entha ki lestanu?",
     "Step 1: 10:30 pm + 8 gantalu.\nStep 2: 10:30 pm nunchi 12:30 am varaku 2 gantalu, migilina 6 gantalu kalipithe 6:30 am.\nFinal answer: 6:30 AM", "6:30"),
    (RS, "Last month electricity bill ₹720, ee month ₹840. Entha perigindi?",
     "Step 1: Ee month bill = ₹840, last month = ₹720.\nStep 2: Difference = 840 − 720 = ₹120.\nFinal answer: ₹120", "120"),
    (RS, "Cab base fare ₹50, km ki ₹12. 15 km ki total entha avutundi?",
     "Step 1: 15 km charge = 12 × 15 = ₹180.\nStep 2: Base fare kalipithe = 180 + 50 = ₹230.\nFinal answer: ₹230", "230"),
]


def all_examples():
    """Yield dicts: task, instruction, input, output, answer."""
    for ins, inp, out in TRANSLATE:
        yield dict(task="translate", instruction=ins, input=inp, output=out, answer="")
    for ins, inp, out in QA:
        yield dict(task="qa", instruction=ins, input=inp, output=out, answer="")
    for ins, inp, out in REWRITE:
        yield dict(task="rewrite", instruction=ins, input=inp, output=out, answer="")
    for ins, inp, out in SUMMARIZE:
        yield dict(task="summarize", instruction=ins, input=inp, output=out, answer="")
    for ins, inp, key, label in CLASSIFY:
        yield dict(task="classify", instruction=ins, input=inp,
                   output='{"%s": "%s"}' % (key, label), answer=label)
    for ins, inp, out, ans in REASONING:
        yield dict(task="reasoning", instruction=ins, input=inp, output=out, answer=ans)
