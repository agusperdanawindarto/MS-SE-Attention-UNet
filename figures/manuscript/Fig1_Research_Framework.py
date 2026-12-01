from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib.lines import Line2D
import matplotlib as mpl
import json
mpl.rcParams.update({"font.family":"DejaVu Sans","pdf.fonttype":42,"ps.fonttype":42,"svg.fonttype":"none","axes.unicode_minus":False})
out=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(5.5,7.5));fig.subplots_adjust(0,0,1,1)
ax.set(xlim=(0,110),ylim=(150,0));ax.axis('off')
colors={"lit":("#F2F4F7","#62758C"),"data":("#EAF3FB","#3478A8"),"base":("#E8EDF5","#48678D"),"proposed":("#E8F5EC","#287A51"),"novel":("#FFF0D6","#A76918"),"train":("#F2F5F7","#52677A"),"eval":("#F2EBFA","#76539C")}
nodes={}
def box(key,x,y,w,h,title,lines,kind,fs=7.4,ts=8.0):
    fc,ec=colors[kind]; nodes[key]=(x,y,w,h)
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.18,rounding_size=1.0",facecolor=fc,edgecolor=ec,linewidth=.85,zorder=3))
    ax.text(x+1.6,y+1.45,title,ha='left',va='top',fontsize=ts,fontweight='bold',color=ec,zorder=4)
    ax.text(x+1.6,y+4.65,lines,ha='left',va='top',fontsize=fs,linespacing=1.16,color='#172733',zorder=4)
def anchor(k,side):
    x,y,w,h=nodes[k];return {"t":(x+w/2,y),"b":(x+w/2,y+h),"l":(x,y+h/2),"r":(x+w,y+h/2)}[side]
def route(points,concept=False,color=None):
    col=color or ("#687C90" if concept else "#324B61")
    if len(points)>2:
        ax.add_line(Line2D([a[0] for a in points[:-1]],[a[1] for a in points[:-1]],lw=.8,color=col,linestyle=(0,(3,2)) if concept else '-',zorder=2,solid_capstyle='round'))
    ax.add_patch(FancyArrowPatch(points[-2],points[-1],arrowstyle='-|>',mutation_scale=8,linewidth=.85,color=col,linestyle=(0,(3,2)) if concept else '-',shrinkA=0,shrinkB=0,zorder=2))
def down(a,b,concept=False):route([anchor(a,'b'),anchor(b,'t')],concept)
box('lit',3,1.3,49,14,'Literature grounding (design only)',
    'U-Net [5]; residual [6]; gates [7]; SE [8]\nMCSE-U-Net [9]; MSMA [10]; RepFed-Net [22]\nProtocol studies [11-13]; no retraining','lit',7.0,7.9)
box('gap',58,1.3,49,14,'Research gap and study questions',
    'Thin-vessel loss and false positives; uncertain\ncapacity and transfer gains. Retrospective\nRQ1-C1 to RQ4-C4 (evaluated below).','lit',7.2,7.9)
route([anchor('lit','r'),anchor('gap','l')],True)
box('fives',3,19,49,12,'FIVES [2]: annotated fundus images',
    '800 image-mask records: official train 600\n(595 unique hashes); official test 200.','data',7.4,7.8)
box('baseline',58,19,49,12,'Existing methods: trained baselines',
    'B1 U-Net [5]; B2 ResUNet [6]; B3 Attention\nU-Net [7] (primary comparator; adapted).','base',7.2,7.8)
route([anchor('gap','b'),anchor('baseline','t')],True)
box('split',3,34,49,12,'SHA-256 grouped splits per seed',
    'Train 510 / validation 90 / test 200 records\n(no exact-hash overlap; test = 199 hashes).','data',7.4,7.9)
down('fives','split')
box('pre',3,49,49,14,'Deterministic preprocessing',
    'Image: area resize 512 x 512, BGR to RGB,\nfloat32 / 255. Mask: nearest-neighbor resize,\nbinary label >127; supplied annotations.','data',7.2,7.8)
down('split','pre')
box('proposed',58,34,49,29,'Proposed: MS-SE Attention U-Net (P)',
    'Replace 4 encoder blocks + bottleneck (B3).\nRetain 4 skip gates and decoder; widths\n24, 48, 96, 192; bottleneck 384.','proposed',7.2,7.8)
ax.add_patch(FancyBboxPatch((59.3,46.5),46.3,12.0,boxstyle="round,pad=.1,rounding_size=.6",facecolor=colors['novel'][0],edgecolor=colors['novel'][1],linewidth=.85,zorder=5))
ax.text(60.4,47.2,'Novel integration (Eqs. 1-3)',ha='left',va='top',fontsize=7.5,fontweight='bold',color=colors['novel'][1],zorder=6)
ax.text(60.4,50.0,'Parallel 3 x 3 / 5 x 5, concat, 1 x 1,\nBN + ReLU; SE channel scaling (ratio 8).\nGate Eqs. (4)-(5) unchanged.',ha='left',va='top',fontsize=6.95,linespacing=1.13,color='#172733',zorder=6)
ax.text(59.5,59.35,'No new operator or loss; no isolated causality.',ha='left',va='top',fontsize=6.8,color='#172733',zorder=6)
# B3 design relationship shown as dashed link, not sequential training.
down('baseline','proposed',True)
box('augment',3,66,49,12,'Training input / validation input',
    'Train: paired H/V flips, brightness +/-0.08,\ncontrast 0.9-1.1, clip [0,1]; val unchanged.','data',7.0,7.7)
down('pre','augment')
box('history',58,66,49,12,'Archived scope (not an extra baseline)',
    '4 architectures x 3 seeds = 12 main runs.\n3 historical EAG runs: B3-equivalent design.','lit',7.0,7.7)
# Training inputs merge separately with model configurations.
box('fit',15,81,80,12,'Common training: seeds 42, 123, 2025',
    'Adam (initial LR 1e-4), batch 4, max 120 epochs, patience 15;\nBCE + (1 - soft Dice), epsilon 1e-6 [Eqs. (6)-(7)]; monitor validation Dice.','train',7.4,8)
route([anchor('augment','b'),(27.5,79.5),(42,79.5),(42,81)])
# right-side routing: both baseline and proposed independently enter common fit
route([anchor('baseline','r'),(108.5,25),(108.5,79.5),(83,79.5),(83,81)])
ax.plot([107,108.5],[48.5,48.5],color='#324B61',lw=.85,zorder=2); ax.plot(108.5,48.5,'o',ms=2.1,color='#324B61',zorder=5)
box('select',15,96,80,11,'Validation-only model selection (per model / seed)',
    'Best validation-Dice checkpoint; threshold 0.10-0.90 (step 0.05).\nFreeze both for FIVES and DRIVE; no test-based selection.','train',7.4,8)
down('fit','select')
box('test',3,111,49,12,'FIVES held-out testing [2]',
    '200 annotations; average within input hash.\n199 unique inputs/run; no augmentation.','data',7.2,7.8)
box('drive',58,111,49,12,'Frozen DRIVE transfer [3]',
    '20 official TRAIN images, 1st manual masks;\nsame preprocessing; no tuning / augmentation.','data',7.0,7.8)
route([anchor('select','b'),(55,109),(27.5,109),anchor('test','t')])
route([(55,109),(82.5,109),anchor('drive','t')])
# Held-out data bypasses all training and selection.
route([anchor('pre','l'),(1.3,56),(1.3,117),anchor('test','l')])
# Output bus, with training record side route.
route([anchor('fit','r'),(109.1,87),(109.1,125),(55,125)],color='#52677A')
route([anchor('test','b'),(27.5,125),(55,125)])
route([anchor('drive','b'),(82.5,125),(55,125)])
ax.text(55,125.55,'Evaluation: scores, predictions and training records',ha='center',va='top',fontsize=7.5,fontweight='bold',color=colors['eval'][1])
box('r1',3,129.5,49,9.8,'RQ1 / C1 - overlap and uncertainty',
    'Dice, IoU; mean/SD, paired t CI, Holm p;\nmatched-image comparison.','eval',7.0,7.6)
box('r2',58,129.5,49,9.8,'RQ2 / C2 - structure and errors',
    'clDice, boundary F1, thin recall, precision,\nsensitivity, FP; masks, Grad-CAM.','eval',6.9,7.6)
box('r3',3,141,49,7.8,'RQ3 / C3 - performance vs capacity',
    'Parameter counts, logged epochs; no runtime.','eval',6.9,7.6)
box('r4',58,141,49,7.8,'RQ4 / C4 - stability and transfer',
    'Three-seed FIVES; DRIVE Dice / clDice.','eval',7.0,7.6)
# Outcomes share a readout bus; lower cards connect via outside edges.
route([(55,128.6),(27.5,128.6),anchor('r1','t')],color='#76539C')
route([(55,128.6),(82.5,128.6),anchor('r2','t')],color='#76539C')
route([(55,128.6),(55,144.9),anchor('r3','r')],color='#76539C')
route([(55,144.9),anchor('r4','l')],color='#76539C')
# Check text bounds against every containing card. Matplotlib renderer in output coordinates.
fig.canvas.draw()
renderer=fig.canvas.get_renderer()
for key,(x,y,w,h) in nodes.items():
    a=ax.transData.transform((x,y));b=ax.transData.transform((x+w,y+h))
    left,right=sorted((a[0],b[0]));bottom,top=sorted((a[1],b[1]))
    for txt in ax.texts:
        tx,ty=txt.get_position()
        if x<=tx<=x+w and y<=ty<=y+h:
            bb=txt.get_window_extent(renderer)
            if bb.x0<left-1 or bb.x1>right+1 or bb.y0<bottom-1 or bb.y1>top+1:
                print("TEXT_OVERFLOW",key,repr(txt.get_text()),round(bb.x1-right,1),round(bottom-bb.y0,1))
for ext in ('pdf','svg','png'):
    fig.savefig(out/f'Fig1_Research_Framework.{ext}',dpi=600 if ext=='png' else 300,facecolor='white')
fig.savefig(out/'preview.png',dpi=180,facecolor='white')
print('Created PDF SVG and PNG')
