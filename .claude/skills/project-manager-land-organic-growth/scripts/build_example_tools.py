import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.comments import Comment
out=sys.argv[1]
F='Arial'
H=Font(name=F,bold=True,color='FFFFFF'); HF=PatternFill('solid',fgColor='1F3864')
T=Font(name=F,bold=True,size=14); N=Font(name=F); BL=Font(name=F,color='0000FF'); B=Font(name=F,bold=True)
Y=PatternFill('solid',fgColor='FFF2CC'); G=PatternFill('solid',fgColor='E2EFDA')
thin=Side(style='thin',color='BFBFBF'); BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
BYLINE='Samin Salehi, PMP · Project Manager Land · github.com/saminsalehi/project-management-resources · CC BY 4.0'
def setup(ws,title,sub,widths):
    ws['A1']=title; ws['A1'].font=T
    ws['A2']=sub; ws['A2'].font=Font(name=F,italic=True,color='595959')
    ws['A3']=BYLINE; ws['A3'].font=Font(name=F,size=9,color='808080')
    for k,v in widths.items(): ws.column_dimensions[k].width=v
def inp(c,v,fmt=None,note=None):
    c.value=v; c.font=BL; c.fill=Y; c.border=BOX
    if fmt: c.number_format=fmt
    if note: c.comment=Comment(note,'Samin Salehi')
def out_(c,v,fmt=None,bold=False):
    c.value=v; c.font=Font(name=F,bold=bold); c.fill=G; c.border=BOX
    if fmt: c.number_format=fmt
def label(c,v,bold=False): c.value=v; c.font=Font(name=F,bold=bold)
USD='$#,##0;($#,##0);-'

# ---------- 1. PMP cost & payback ----------
if 'pmp' in out:
    wb=Workbook(); ws=wb.active; ws.title='Calculator'
    setup(ws,'PMP® Cost and Payback Calculator','Estimate what the PMP costs you and how long the salary difference might take to pay it back. Yellow cells are inputs.',{'A':52,'B':18,'C':70})
    r=5; label(ws.cell(r,1),'1. One-time costs (USD)',True)
    rows=[('PMP exam fee',575,'Check the current fee on pmi.org before you rely on this number. Fees differ for PMI members and non-members and have changed during 2026.'),
          ('PMI membership (optional; lowers the exam fee)',0,'Enter your membership cost if you join. Membership usually lowers the exam fee, so update both cells together.'),
          ('35 contact hours course',300,'Required by PMI before you apply. Prices range from free/low-cost (some employer programs) to well over $1,000.'),
          ('Practice exams and study books',150,'Your estimate.'),
          ('Other (retake buffer, etc.)',0,'Your estimate. A retake costs extra; check pmi.org.')]
    start=r+1
    for i,(l,v,n) in enumerate(rows):
        label(ws.cell(start+i,1),l); inp(ws.cell(start+i,2),v,USD); ws.cell(start+i,3).value=n; ws.cell(start+i,3).font=Font(name=F,size=9,color='595959')
    end=start+len(rows)-1
    tot=end+1; label(ws.cell(tot,1),'Total one-time cost',True); out_(ws.cell(tot,2),f'=SUM(B{start}:B{end})',USD,True)
    r=tot+2; label(ws.cell(r,1),'2. Your time',True)
    label(ws.cell(r+1,1),'Study hours you expect to spend'); inp(ws.cell(r+1,2),120,'0','Many candidates plan for roughly 60–200 hours. Use your own estimate.')
    label(ws.cell(r+2,1),'What one hour of your time is worth to you ($)'); inp(ws.cell(r+2,2),0,USD,'Optional. Leave at 0 to ignore time cost.')
    label(ws.cell(r+3,1),'Time cost'); out_(ws.cell(r+3,2),f'=B{r+1}*B{r+2}',USD)
    tc=r+3
    r=tc+2; label(ws.cell(r,1),'3. Upkeep (every 3-year cycle)',True)
    label(ws.cell(r+1,1),'Renewal fee per 3-year cycle'); inp(ws.cell(r+1,2),150,USD,'Check pmi.org. Renewal needs 60 PDUs every 3 years plus a fee (lower for members).')
    label(ws.cell(r+2,1),'Cost of earning 60 PDUs (courses, events)'); inp(ws.cell(r+2,2),0,USD,'Many PDUs can be earned free (webinars, work as a practitioner, giving back).')
    label(ws.cell(r+3,1),'Upkeep per year'); out_(ws.cell(r+3,2),f'=(B{r+1}+B{r+2})/3',USD)
    up=r+3
    r=up+2; label(ws.cell(r,1),'4. Expected salary effect',True)
    label(ws.cell(r+1,1),'Your current annual salary'); inp(ws.cell(r+1,2),85000,USD,'Your number.')
    label(ws.cell(r+2,1),'Raise you realistically expect from the PMP (%)'); inp(ws.cell(r+2,2),0.05,'0.0%','Be conservative. The PMI survey gap below compares groups of people; it is not a guaranteed raise for one person.')
    label(ws.cell(r+3,1),'Expected extra salary per year (before tax)'); out_(ws.cell(r+3,2),f'=B{r+1}*B{r+2}',USD)
    ext=r+3
    r=ext+2; label(ws.cell(r,1),'5. Results',True)
    label(ws.cell(r+1,1),'Total first-year cost (one-time + time)'); out_(ws.cell(r+1,2),f'=B{tot}+B{tc}',USD,True)
    label(ws.cell(r+2,1),'Net yearly benefit after upkeep'); out_(ws.cell(r+2,2),f'=B{ext}-B{up}',USD,True)
    label(ws.cell(r+3,1),'Payback period (months)'); out_(ws.cell(r+3,2),f'=IF(B{r+2}>0,B{r+1}/B{r+2}*12,"No payback at these inputs")','0.0',True)
    label(ws.cell(r+4,1),'Net benefit over 3 years'); out_(ws.cell(r+4,2),f'=B{r+2}*3-B{r+1}',USD,True)
    res=r
    r=res+6; label(ws.cell(r,1),'Reference: PMI Earning Power survey, 14th edition (2025)',True)
    label(ws.cell(r+1,1),'U.S. median salary, PMP holders'); inp(ws.cell(r+1,2),135000,USD,'Source: PMI press release, Nov 13, 2025, "PMP Certification Holders Build Career Momentum..." pmi.org/about/press-media/2025')
    label(ws.cell(r+2,1),'U.S. median salary, not certified'); inp(ws.cell(r+2,2),109157,USD,'Same source.')
    label(ws.cell(r+3,1),'Survey gap (group medians, not a promise)'); out_(ws.cell(r+3,2),f'=B{r+1}/B{r+2}-1','0.0%')
    ws.cell(r+5,1).value='Notes: inputs in blue on yellow are examples; replace them with your own. All amounts are USD. Canadian readers: enter CAD values consistently in every cell; the math is the same.'
    ws.cell(r+6,1).value='PMP® is a registered mark of the Project Management Institute, Inc. This workbook is not affiliated with PMI. Educational use only; not financial advice.'
    for c in (ws.cell(r+5,1),ws.cell(r+6,1)): c.font=Font(name=F,size=9,color='595959')
    for row in ws.iter_rows():
        for c in row:
            if c.font.name!=F: c.font=Font(name=F,bold=c.font.bold,italic=c.font.italic,size=c.font.size,color=c.font.color)
    wb.save(out)

# ---------- 2. Earned value ----------
if 'earned' in out:
    wb=Workbook(); ws=wb.active; ws.title='EVM Calculator'
    setup(ws,'Earned Value Calculator (EVM)','Enter BAC, planned %, actual % complete and actual cost per period. Yellow = inputs. Example: 10-week office fit-out.',{'A':12,'B':16,'C':16,'D':16,'E':14,'F':14,'G':14,'H':14,'I':10,'J':10,'K':16,'L':16,'M':28})
    label(ws['A5'],'Budget at Completion (BAC)',True); inp(ws['D5'],250000,USD,'Total approved budget for the work being measured.')
    hdr=['Period','Planned % complete (cumulative)','Actual % complete (cumulative)','Actual Cost AC (cumulative)','Planned Value PV','Earned Value EV','Schedule Variance SV','Cost Variance CV','SPI','CPI','Estimate at Completion EAC','Estimate to Complete ETC','Status']
    for i,h in enumerate(hdr,1):
        c=ws.cell(7,i,h); c.font=H; c.fill=HF; c.alignment=Alignment(wrap_text=True,vertical='center'); c.border=BOX
    ws.row_dimensions[7].height=45
    planned=[.05,.12,.22,.34,.46,.58,.70,.82,.93,1.0]
    actual=[.04,.10,.19,.30,.41,None,None,None,None,None]
    ac=[14000,32000,55000,84000,112000,None,None,None,None,None]
    for i in range(10):
        r=8+i
        ws.cell(r,1,f'Week {i+1}').font=N
        inp(ws.cell(r,2),planned[i],'0%'); inp(ws.cell(r,3),actual[i],'0%'); inp(ws.cell(r,4),ac[i],USD)
        out_(ws.cell(r,5),f'=$D$5*B{r}',USD)
        out_(ws.cell(r,6),f'=IF(C{r}="","",$D$5*C{r})',USD)
        out_(ws.cell(r,7),f'=IF(F{r}="","",F{r}-E{r})',USD)
        out_(ws.cell(r,8),f'=IF(OR(F{r}="",D{r}=""),"",F{r}-D{r})',USD)
        out_(ws.cell(r,9),f'=IF(OR(F{r}="",E{r}=0),"",F{r}/E{r})','0.00')
        out_(ws.cell(r,10),f'=IF(OR(F{r}="",D{r}="",D{r}=0),"",F{r}/D{r})','0.00')
        out_(ws.cell(r,11),f'=IF(OR(J{r}="",J{r}=0),"",$D$5/J{r})',USD)
        out_(ws.cell(r,12),f'=IF(K{r}="","",K{r}-D{r})',USD)
        out_(ws.cell(r,13),f'=IF(I{r}="","",IF(AND(I{r}>=1,J{r}>=1),"On/ahead of plan",IF(AND(I{r}<1,J{r}<1),"Behind & over budget",IF(I{r}<1,"Behind schedule","Over budget"))))')
    red=PatternFill('solid',fgColor='F8CBAD')
    ws.conditional_formatting.add('I8:J17',CellIsRule(operator='lessThan',formula=['0.95'],fill=red))
    ws['A20']='How to read it'; ws['A20'].font=B
    notes=['PV = BAC × planned %. EV = BAC × actual % complete. AC = what you actually spent.',
           'SV = EV − PV (negative = behind schedule). CV = EV − AC (negative = over budget).',
           'SPI = EV ÷ PV, CPI = EV ÷ AC. Below 1.00 is unfavorable. Cells below 0.95 turn red.',
           'EAC = BAC ÷ CPI assumes the current cost performance continues. It is one of several EAC formulas.',
           'Leave future periods blank in columns C and D; their results stay empty until you fill them in.',
           'Example numbers are invented for teaching. Related guide: guides/03 (Tracking progress: schedule and cost variance).']
    for i,n in enumerate(notes): ws.cell(21+i,1,n).font=Font(name=F,size=10)
    ws.freeze_panes='B8'
    wb.save(out)

# ---------- 3. Risk register ----------
if 'risk' in out:
    wb=Workbook(); ws=wb.active; ws.title='Risk Register'
    setup(ws,'Risk Register with Automatic Scoring','Pick Likelihood and Impact (1–5); score, rating and color update automatically. Yellow = inputs.',{'A':8,'B':12,'C':52,'D':16,'E':11,'F':11,'G':9,'H':11,'I':16,'J':14,'K':42,'L':28,'M':12,'N':13})
    hdr=['ID','Date raised','Risk (If… then…)','Category','Likelihood (1–5)','Impact (1–5)','Score','Rating','Owner','Response','Response actions','Trigger','Status','Last reviewed']
    for i,h in enumerate(hdr,1):
        c=ws.cell(5,i,h); c.font=H; c.fill=HF; c.alignment=Alignment(wrap_text=True,vertical='center'); c.border=BOX
    ex=[('R-001','2026-12-01','If shop drawing approval is late, then millwork fabrication starts late and the fit-out finish date slips','Schedule',3,4,'PM','Reduce','Agree a review deadline with the design team; track submittals weekly','Approval not received within 10 business days','Open','2026-12-04'),
        ('R-002','2026-12-01','If the client adds rooms after scope sign-off, then cost and schedule grow without approval','Scope',3,3,'PM','Reduce','Use the change request process for every addition','Request arrives outside the change process','Open','2026-12-04'),
        ('R-003','2026-12-02','If a key supplier delivery is delayed, then installation crews sit idle','Procurement',2,4,'Coordinator','Reduce','Confirm delivery dates weekly; sequence work that can proceed meanwhile','Supplier changes date','Open','2026-12-04'),
        ('R-004','2026-12-02','If the inspection is failed, then occupancy is delayed','Quality',2,5,'Site lead','Avoid','Pre-inspection walkthrough with checklist one week before','Pre-inspection finds open items','Open','2026-12-04')]
    from datetime import date
    for i in range(40):
        r=6+i
        e=ex[i] if i<len(ex) else None
        vals=e if e else ('',)*12
        cols=[1,2,3,4,5,6,9,10,11,12,13,14]
        for col,v in zip(cols,vals):
            c=ws.cell(r,col); inp(c,(v if v!='' else None))
            if col==2 or col==14:
                if v: c.value=date.fromisoformat(v)
                c.number_format='yyyy-mm-dd'
            if col in (3,11,12): c.alignment=Alignment(wrap_text=True,vertical='top')
        out_(ws.cell(r,7),f'=IF(OR(E{r}="",F{r}=""),"",E{r}*F{r})','0')
        out_(ws.cell(r,8),f'=IF(G{r}="","",IF(G{r}>=15,"High",IF(G{r}>=8,"Medium","Low")))')
    dv=DataValidation(type='whole',operator='between',formula1='1',formula2='5',allow_blank=True,showErrorMessage=True,error='Enter a whole number from 1 to 5')
    ws.add_data_validation(dv); dv.add('E6:F45')
    dv2=DataValidation(type='list',formula1='"Avoid,Reduce,Transfer,Accept,Escalate"',allow_blank=True); ws.add_data_validation(dv2); dv2.add('J6:J45')
    dv3=DataValidation(type='list',formula1='"Open,Monitoring,Occurred (moved to issue log),Closed"',allow_blank=True); ws.add_data_validation(dv3); dv3.add('M6:M45')
    ws.conditional_formatting.add('H6:H45',CellIsRule(operator='equal',formula=['"High"'],fill=PatternFill('solid',fgColor='F8CBAD')))
    ws.conditional_formatting.add('H6:H45',CellIsRule(operator='equal',formula=['"Medium"'],fill=PatternFill('solid',fgColor='FFE699')))
    ws.conditional_formatting.add('H6:H45',CellIsRule(operator='equal',formula=['"Low"'],fill=PatternFill('solid',fgColor='C6E0B4')))
    ws.freeze_panes='D6'
    # Summary + matrix
    s=wb.create_sheet('Summary')
    setup(s,'Risk Summary','Counts update from the Risk Register sheet.',{'A':28,'B':12,'C':10,'D':10,'E':10,'F':10,'G':10})
    for i,(l,f) in enumerate([('Open risks','=COUNTIF(\'Risk Register\'!M6:M45,"Open")+COUNTIF(\'Risk Register\'!M6:M45,"Monitoring")'),('High','=COUNTIF(\'Risk Register\'!H6:H45,"High")'),('Medium','=COUNTIF(\'Risk Register\'!H6:H45,"Medium")'),('Low','=COUNTIF(\'Risk Register\'!H6:H45,"Low")')]):
        label(s.cell(5+i,1),l,True); out_(s.cell(5+i,2),f,'0')
    label(s['A11'],'Heat map: number of risks by Likelihood (rows) × Impact (columns)',True)
    for j in range(1,6):
        c=s.cell(12,2+j,f'Impact {j}'); c.font=H; c.fill=HF
    for i in range(5,0,-1):
        r=12+(6-i); c=s.cell(r,2,f'Likelihood {i}'); c.font=H; c.fill=HF
        for j in range(1,6):
            cell=s.cell(r,2+j); out_(cell,f"=COUNTIFS('Risk Register'!$E$6:$E$45,{i},'Risk Register'!$F$6:$F$45,{j})",'0')
            sc=i*j; cell.fill=PatternFill('solid',fgColor=('F8CBAD' if sc>=15 else 'FFE699' if sc>=8 else 'C6E0B4'))
    s['A19']='Rating bands: Score = Likelihood × Impact. 15–25 High, 8–14 Medium, 1–7 Low. Adjust the bands to your organization\'s risk policy.'
    s['A20']='Example risks are illustrative only. Related: guides/04 Risk vs. Issue vs. Change, checklists/risk-and-change-review-checklist.md'
    for c in (s['A19'],s['A20']): c.font=Font(name=F,size=9,color='595959')
    wb.save(out)
