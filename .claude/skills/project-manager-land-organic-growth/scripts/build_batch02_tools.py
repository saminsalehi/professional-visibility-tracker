import sys
from datetime import date
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import CellIsRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.comments import Comment
out=sys.argv[1]; F='Arial'
H=Font(name=F,bold=True,color='FFFFFF'); HF=PatternFill('solid',fgColor='1F3864')
BL=Font(name=F,color='0000FF'); Y=PatternFill('solid',fgColor='FFF2CC'); G=PatternFill('solid',fgColor='E2EFDA')
thin=Side(style='thin',color='BFBFBF'); BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
BYLINE='Samin Salehi, PMP · Project Manager Land · github.com/saminsalehi/project-management-resources · CC BY 4.0'
USD='$#,##0;($#,##0);-'
def setup(ws,t,s,w):
    ws['A1']=t; ws['A1'].font=Font(name=F,bold=True,size=14)
    ws['A2']=s; ws['A2'].font=Font(name=F,italic=True,color='595959')
    ws['A3']=BYLINE; ws['A3'].font=Font(name=F,size=9,color='808080')
    for k,v in w.items(): ws.column_dimensions[k].width=v
def inp(c,v,fmt=None,note=None):
    c.value=v; c.font=BL; c.fill=Y; c.border=BOX
    if fmt: c.number_format=fmt
    if note: c.comment=Comment(note,'Samin Salehi')
def calc(c,v,fmt=None,bold=False):
    c.value=v; c.font=Font(name=F,bold=bold); c.fill=G; c.border=BOX
    if fmt: c.number_format=fmt
def lab(c,v,bold=False): c.value=v; c.font=Font(name=F,bold=bold)
def hdr(ws,row,names):
    for i,h in enumerate(names,1):
        c=ws.cell(row,i,h); c.font=H; c.fill=HF; c.alignment=Alignment(wrap_text=True,vertical='center'); c.border=BOX
    ws.row_dimensions[row].height=32

if 'pdu' in out:
    wb=Workbook(); ws=wb.active; ws.title='PDU Log'
    setup(ws,'PMP® PDU Tracker (3-year renewal cycle)','Log each activity; the Summary sheet checks the PMP renewal rules. Yellow = inputs.',{'A':12,'B':44,'C':26,'D':30,'E':10,'F':30})
    hdr(ws,5,['Date','Activity','Provider / source','Category','PDUs','Evidence / notes'])
    cats='"Education - Ways of Working,Education - Power Skills,Education - Business Acumen,Giving Back - Working as a Practitioner,Giving Back - Volunteering/Mentoring/Content"'
    ex=[('2027-01-15','Agile and hybrid delivery webinar','PMI chapter webinar','Education - Ways of Working',2,'Certificate saved'),
        ('2027-02-10','Negotiation skills course','Online course','Education - Power Skills',6,'Course certificate'),
        ('2027-03-05','Reading: construction contracts and change orders','Book','Education - Business Acumen',3,'Reading notes'),
        ('2027-03-31','Working as a project manager (Q1)','Employer','Giving Back - Working as a Practitioner',2,'Role description')]
    for i in range(60):
        r=6+i; e=ex[i] if i<len(ex) else (None,)*6
        inp(ws.cell(r,1),date.fromisoformat(e[0]) if e[0] else None,'yyyy-mm-dd')
        for j in range(1,6): inp(ws.cell(r,1+j),e[j])
    dv=DataValidation(type='list',formula1=cats,allow_blank=True); ws.add_data_validation(dv); dv.add('D6:D65')
    dv2=DataValidation(type='decimal',operator='between',formula1='0',formula2='60',allow_blank=True); ws.add_data_validation(dv2); dv2.add('E6:E65')
    ws.freeze_panes='A6'
    s=wb.create_sheet('Summary')
    setup(s,'Renewal Summary','Checks PMI\'s PMP renewal requirements. Confirm current rules at pmi.org/certifications/project-management-pmp/maintain-and-renew-pmp',{'A':46,'B':16,'C':16,'D':40})
    lab(s['A5'],'Cycle start date (your certification date)',True); inp(s['B5'],date(2027,1,1),'yyyy-mm-dd','Your PMP cycle starts on the date you earned (or last renewed) the certification.')
    lab(s['A6'],'Cycle end date (3 years)'); calc(s['B6'],'=EDATE(B5,36)-1','yyyy-mm-dd')
    lab(s['A7'],'Days left in cycle'); calc(s['B7'],'=MAX(0,B6-TODAY())','#,##0')
    hdr(s,9,['Requirement','Earned','Required','Status'])
    L="'PDU Log'!$E$6:$E$65"; C="'PDU Log'!$D$6:$D$65"
    rows=[('Education - Ways of Working',f'=SUMIF({C},"Education - Ways of Working",{L})',8),
          ('Education - Power Skills',f'=SUMIF({C},"Education - Power Skills",{L})',8),
          ('Education - Business Acumen',f'=SUMIF({C},"Education - Business Acumen",{L})',8),
          ('Education total','=SUM(B10:B12)',35),
          ('Giving Back logged',f'=SUMIF({C},"Giving Back*",{L})',None),
          ('Giving Back counted (max 25)','=MIN(B14,25)',None),
          ('Total countable PDUs','=B13+B15',60)]
    for i,(n,f,req) in enumerate(rows):
        r=10+i; lab(s.cell(r,1),n,i in (3,6)); calc(s.cell(r,2),f,'0.0',i in (3,6))
        if req is not None:
            inp(s.cell(r,3),req,'0','PMI requirement; update if PMI changes the rules.')
            calc(s.cell(r,4),f'=IF(B{r}>=C{r},"Met","Need "&TEXT(C{r}-B{r},"0.0")&" more")')
    calc(s['D14'],'=IF(B14>25,"Only 25 count toward renewal","OK")')
    s.conditional_formatting.add('D10:D16',CellIsRule(operator='equal',formula=['"Met"'],fill=PatternFill('solid',fgColor='C6E0B4')))
    lab(s['A18'],'Ready to renew?',True); calc(s['B18'],'=IF(AND(D10="Met",D11="Met",D12="Met",D13="Met",D16="Met"),"Yes","Not yet")',None,True)
    s['A20']='Rules used (PMI, checked Dec 2026): 60 PDUs per 3-year cycle; at least 35 Education PDUs with at least 8 in each Talent Triangle area; up to 25 Giving Back PDUs. A renewal fee also applies.'
    s['A21']='PMP® is a registered mark of the Project Management Institute, Inc. Not affiliated with PMI. Example entries are illustrative.'
    for c in (s['A20'],s['A21']): c.font=Font(name=F,size=9,color='595959')
    wb.save(out)

if 'wbs' in out:
    wb=Workbook(); ws=wb.active; ws.title='WBS Estimate'
    setup(ws,'WBS and Bottom-Up Cost Estimate','Break the work into small pieces, estimate each one, and add them up. Example: small business website. Yellow = inputs.',{'A':8,'B':26,'C':40,'D':14,'E':10,'F':11,'G':12,'H':12,'I':13,'J':11,'K':14,'L':30})
    lab(ws['A4'],''); 
    hdr(ws,5,['WBS ID','Deliverable (level 1)','Work package','Owner','Labor hours','Rate ($/hr)','Materials / licenses ($)','Other ($)','Base cost ($)','Contingency %','Estimate ($)','Basis of estimate / assumptions'])
    ex=[('1.1','Planning','Kickoff, goals and scope sign-off','PM',12,75,0,0,0.05,'Two workshops + write-up'),
        ('1.2','Planning','Schedule and risk register','PM',8,75,0,0,0.05,''),
        ('2.1','Design','Sitemap and wireframes','Designer',20,65,0,0,0.10,'5 page templates'),
        ('2.2','Design','Visual design and client review','Designer',24,65,0,0,0.15,'2 review rounds included'),
        ('3.1','Build','Page build (5 templates)','Developer',40,70,0,0,0.15,''),
        ('3.2','Build','Contact form and email setup','Developer',6,70,0,0,0.10,''),
        ('3.3','Build','Hosting, domain and theme license','Developer',2,70,300,0,0.00,'Annual costs, year 1'),
        ('4.1','Content','Copywriting and photos','Client + writer',16,55,200,0,0.20,'Risk: client content late'),
        ('5.1','Testing & launch','Testing, fixes and launch','Developer',10,70,0,0,0.10,''),
        ('5.2','Testing & launch','Training and handover','PM',4,75,0,0,0.05,'')]
    for i in range(40):
        r=6+i; e=ex[i] if i<len(ex) else (None,)*10
        for col,v in zip([1,2,3,4,5,6,7,8,10,12],e):
            c=ws.cell(r,col); inp(c,v)
            if col in (6,7,8): c.number_format=USD
            if col==10: c.number_format='0%'
        calc(ws.cell(r,9),f'=IF(AND(E{r}="",G{r}="",H{r}=""),"",N(E{r})*N(F{r})+N(G{r})+N(H{r}))',USD)
        calc(ws.cell(r,11),f'=IF(I{r}="","",I{r}*(1+N(J{r})))',USD)
    ws.freeze_panes='C6'
    s=wb.create_sheet('Summary')
    setup(s,'Estimate Summary','Rolls up the work packages by deliverable.',{'A':28,'B':16,'C':16,'D':14})
    hdr(s,5,['Deliverable','Base cost ($)','Estimate with contingency ($)','Share of total'])
    dl=['Planning','Design','Build','Content','Testing & launch','Other']
    for i,d in enumerate(dl):
        r=6+i; inp(s.cell(r,1),d)
        calc(s.cell(r,2),f"=SUMIF('WBS Estimate'!$B$6:$B$45,A{r},'WBS Estimate'!$I$6:$I$45)",USD)
        calc(s.cell(r,3),f"=SUMIF('WBS Estimate'!$B$6:$B$45,A{r},'WBS Estimate'!$K$6:$K$45)",USD)
        calc(s.cell(r,4),f'=IF($C$13=0,0,C{r}/$C$13)','0.0%')
    lab(s['A13'],'Total (work packages)',True); calc(s['B13'],'=SUM(B6:B11)',USD,True); calc(s['C13'],'=SUM(C6:C11)',USD,True)
    lab(s['A14'],'Check: all rows assigned to a deliverable'); calc(s['C14'],"=IF(ABS(SUM('WBS Estimate'!K6:K45)-C13)<0.01,\"OK\",\"Some rows use a deliverable name not listed in column A\")")
    lab(s['A16'],'Management reserve %'); inp(s['B16'],0.05,'0%','Held by the sponsor for unknown-unknowns; not part of the team\'s budget.')
    lab(s['A17'],'Total budget request',True); calc(s['C17'],'=C13*(1+B16)',USD,True)
    s['A19']='Contingency (per row) covers identified risks; management reserve covers unidentified ones. Example rates and hours are invented for teaching.'
    s['A20']='Related: guides/02 The Five Project Management Basics (website example), templates/scope-statement.md, tools/earned-value-calculator.xlsx'
    for c in (s['A19'],s['A20']): c.font=Font(name=F,size=9,color='595959')
    wb.save(out)
