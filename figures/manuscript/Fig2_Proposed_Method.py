from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch,FancyArrowPatch
from matplotlib.lines import Line2D
import matplotlib as mpl
mpl.rcParams.update({"font.family":"DejaVu Sans","pdf.fonttype":42,"ps.fonttype":42,"svg.fonttype":"none","mathtext.fontset":"dejavusans"})
out=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(6.3,8.9));fig.subplots_adjust(0,0,1,1)
ax.set(xlim=(0,126),ylim=(178,0));ax.axis('off')
palette={'base':('#E9EFF7','#48678D'),'shared':('#F0F3F5','#52677A'),'proposed':('#E7F5EC','#287A51'),'novel':('#FFF0D5','#A76918'),'out':('#E7F1FA','#3478A8')}
nodes={}; checks=[]
def label(x,y,s,size=8.4,weight='normal',color='#182B38',ha='center',va='center'):
 return ax.text(x,y,s,fontsize=size,fontweight=weight,color=color,ha=ha,va=va,linespacing=1.14,zorder=5)
def frame(x,y,w,h,fc,ec,lw=1):
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.1,rounding_size=.9',facecolor=fc,edgecolor=ec,linewidth=lw,zorder=0))
def node(k,x,y,w,h,s,c='shared',fs=8.0,bold=False):
 fc,ec=palette[c];nodes[k]=(x,y,w,h)
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.12,rounding_size=.65',facecolor=fc,edgecolor=ec,linewidth=.85,zorder=3))
 t=label(x+w/2,y+h/2,s,fs,'bold' if bold else 'normal',ec if bold else '#172733');checks.append((k,t,x,y,w,h))
def pt(k,s):
 x,y,w,h=nodes[k];return {'t':(x+w/2,y),'b':(x+w/2,y+h),'l':(x,y+h/2),'r':(x+w,y+h/2)}[s]
def arrow(points,color='#344C60',style='-'):
 if len(points)>2:
  ax.add_line(Line2D([x[0] for x in points[:-1]],[x[1] for x in points[:-1]],lw=.85,color=color,linestyle=style,zorder=2,solid_capstyle='round'))
 ax.add_patch(FancyArrowPatch(points[-2],points[-1],arrowstyle='-|>',mutation_scale=8.5,linewidth=.85,color=color,linestyle=style,shrinkA=0,shrinkB=0,zorder=2))
def conn(a,s,b,t,color='#344C60'):arrow([pt(a,s),pt(b,t)],color)
def panel(prefix,x,prop):
 frame(x,2,60,72,'#FCFDFE',palette['proposed' if prop else 'base'][1])
 label(x+2,4.5,('B  Proposed model (P)' if prop else 'A  Baseline model (B3)'),10.5,'bold',palette['proposed' if prop else 'base'][1],ha='left')
 label(x+2,8.2,('MS-SE Attention U-Net' if prop else 'Attention U-Net [7]'),9.1,'bold',ha='left')
 ex=x+2.5;dx=x+36;ew=21.5;dw=21.5
 node(prefix+'in',ex,11,ew,6,'RGB input\n512 x 512 x 3','out',7.7,True)
 node(prefix+'out',dx,11,dw,6,'1 x 1 sigmoid\n512 x 512 x 1 (p)','out',7.8,True)
 ys=[20.5,30.5,40.5,50.5];sh=[512,256,128,64];cs=[24,48,96,192]
 for i,(y,h,c) in enumerate(zip(ys,sh,cs),1):
  node(prefix+'e'+str(i),ex,y,ew,7.1,('E%d: MS-SE'%i if prop else 'E%d: Conv block'%i)+'\n'+f'{h} x {h} x {c}','novel' if prop else 'base',7.9,True)
  node(prefix+'d'+str(i),dx,y,dw,7.1,f'D{i}: U/P, AG, cat\nConv block; {c} ch','shared',7.7)
  conn(prefix+'e'+str(i),'r',prefix+'d'+str(i),'l','#48678D')
  label(x+30,y+2.1,'skip X',6.9,color='#48678D')
  if i==1:
   conn(prefix+'in','b',prefix+'e1','t');conn(prefix+'d1','t',prefix+'out','b')
  else:
   conn(prefix+'e'+str(i-1),'b',prefix+'e'+str(i),'t');conn(prefix+'d'+str(i),'t',prefix+'d'+str(i-1),'b')
 node(prefix+'bot',ex,60.5,ew,7.1,('MS-SE bottleneck' if prop else 'Conv bottleneck')+'\n32 x 32 x 384','novel' if prop else 'base',7.8,True)
 conn(prefix+'e4','b',prefix+'bot','t')
 arrow([pt(prefix+'bot','r'),(dx+dw/2,64.05),pt(prefix+'d4','b')])
 label(x+2.4,70.4,('Five MS-SE replacements; same decoder and gates.' if prop else 'B1 U-Net: Conv; B2 ResUNet: residual;\nboth use direct skips.'),7.4,ha='left',color=palette['proposed' if prop else 'base'][1])
panel('b',1.5,False);panel('p',64.5,True)
label(63,77,'Shared: max-pool 2 x 2 down; U/P = bilinear up 2 x 2 + 1 x 1 projection up.',8.2,'bold')
label(63,80.2,'Conv block = [Conv 3 x 3, BN, ReLU] x 2; cat = channel concatenation; AG = additive gate.',7.8)
# Proposed details: two inset modules and shared objective.
frame(1.5,83,123,36.5,'#FFFCF6',palette['novel'][1])
label(4,85.5,'P1  MS-SE block: distinctive encoder and bottleneck integration',9.7,'bold',palette['novel'][1],ha='left')
node('x',4,92,12,8,'Input X','novel',8.3,True)
node('c3',20,89,17,6,'Conv 3 x 3\nC channels','novel',7.8)
node('c5',20,98,17,6,'Conv 5 x 5\nC channels','novel',7.8)
node('cat',41,92,16,8,'Concat\n2C','novel',8)
node('z',61,92,22,8,'1 x 1, BN, ReLU\nZ (C channels)','novel',7.8)
node('se',87,92,20,8,'GAP; Dense r\nReLU; Dense C\nSigmoid','novel',6.8)
node('mul',111,92,11,8,'Scale\nZ tilde','novel',7.7,True)
arrow([pt('x','r'),(18,96),(18,92),pt('c3','l')]);arrow([(18,96),(18,101),pt('c5','l')])
arrow([pt('c3','r'),(39,92),(39,96),pt('cat','l')]);ax.plot([37,39,39],[101,101,96],color='#344C60',lw=.85,zorder=2);ax.plot(39,96,'o',ms=2.2,color='#344C60',zorder=5)
conn('cat','r','z','l');conn('z','r','se','l');conn('se','r','mul','l');label(109,94.5,'s',7.4,color='#A76918')
arrow([pt('z','b'),(72,106),(116.5,106),pt('mul','b')],color='#A76918')
label(95,104.6,'Z bypass',7.3,color='#A76918')
label(63,109.1,r'$Z=\mathrm{ReLU}(\mathrm{BN}(\mathrm{Conv}_{1\times1}([\mathrm{Conv}_{3\times3}(X),\mathrm{Conv}_{5\times5}(X)])))$  (1)',10)
label(63,113.1,r'$s=\sigma(W_2\,\mathrm{ReLU}(W_1\,\mathrm{GAP}(Z)+b_1)+b_2),\quad r=\max(\lfloor C/8\rfloor,1)$  (2)',9.7)
label(63,117,r'$\widetilde{Z}=Z\odot s$  (3)    Channel-wise scaling; same-padding kernels.',9)
# Gate and decoder detail
frame(1.5,121,123,26.5,'#F8FAFC',palette['shared'][1])
label(4,123.4,'P2  Decoder step: shared additive gate and reconstruction (adopted from B3)',9.7,'bold',palette['shared'][1],ha='left')
node('deep',4,128,16,7,'Deeper\nfeature','shared',7.7)
node('proj',24,128,20,7,'U/P\nG (C channels)','shared',7.9)
node('skip',4,138,16,6.5,'Encoder\nskip X','base',7.7)
node('gate',49,136.7,25,8,'1 x 1 projections\nsum, ReLU, psi, sigmoid','shared',7.5)
node('weight',78,136.7,15,8,'Scale skip\nX tilde','shared',7.6)
node('fuse',78,128,15,7,'Concat\nG, X tilde','shared',7.6)
node('dec',97,128,25,7,'Conv block\nD (C channels)','shared',7.9,True)
conn('deep','r','proj','l');conn('proj','r','fuse','l');conn('fuse','r','dec','l')
arrow([pt('proj','b'),(34,140.7),pt('gate','l')]);arrow([pt('skip','r'),(22,141.25),(22,143.8),(49,143.8)],'#48678D')
conn('gate','r','weight','l');label(76,139.2,r'$\alpha$',7.5);conn('weight','t','fuse','b')
# Original X bypass to multiplier, avoid crossing other edges by routing below.
arrow([pt('skip','b'),(12,146),(85.5,146),pt('weight','b')],'#48678D')
# formula in dedicated adjacent strip (below)
label(63,150.1,r'$\alpha=\sigma(\psi(\mathrm{ReLU}(W_xX+W_gG+b)))$  (4)    $\widetilde{X}=\alpha\odot X$  (5)',10)
label(63,153.2,r'Gate projection width $\max(\lfloor C/2\rfloor,1)$; $\psi$: one-channel 1 x 1 projection.',8.0)
frame(1.5,155.5,123,21.2,'#F0F3F5',palette['shared'][1])
label(4,158.0,'Shared training objective (not a new loss)',8.9,'bold',palette['shared'][1],ha='left')
label(63,163.5,r'$\mathcal{L}=\mathcal{L}_{\mathrm{BCE}}+(1-D_{\mathrm{soft}})$ (6)     $D_{\mathrm{soft}}=\frac{2\sum_i y_i p_i+\varepsilon}{\sum_i y_i+\sum_i p_i+\varepsilon}$ (7)',10.0)
label(63,171.0,r'Train: mean BCE (p, y); flattened batch soft Dice, $\varepsilon=10^{-6}$; Adam, initial LR $10^{-4}$.',8.0)
label(63,174.0,r'Inference: vessel mask $1[p\geq\tau]$; $\tau$ selected on validation only.',8.0)
fig.canvas.draw();renderer=fig.canvas.get_renderer();bad=[]
for k,t,x,y,w,h in checks:
 a=ax.transData.transform((x,y));b=ax.transData.transform((x+w,y+h));l,r=sorted([a[0],b[0]]);bot,top=sorted([a[1],b[1]]);bb=t.get_window_extent(renderer)
 if bb.x0<l-1 or bb.x1>r+1 or bb.y0<bot-1 or bb.y1>top+1:bad.append(k)
print('OVERFLOW',bad)
assert not bad
for ext in ('pdf','svg','png'):
 fig.savefig(out/f'Fig2_Proposed_Method.{ext}',dpi=600 if ext=='png' else 300,facecolor='white')
fig.savefig(out/'preview.png',dpi=180,facecolor='white')
print('Created vector PDF and SVG plus 600-dpi PNG')
