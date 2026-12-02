import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np, os
OUT='/mnt/data/bagging_random_forest_notes/images'
os.makedirs(OUT,exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10})

def box(ax,xy,w,h,text,fc='#eef3fb',ec='#34495e',fs=9):
    p=FancyBboxPatch(xy,w,h,boxstyle='round,pad=0.03,rounding_size=0.08',fc=fc,ec=ec,lw=1.2)
    ax.add_patch(p); ax.text(xy[0]+w/2,xy[1]+h/2,text,ha='center',va='center',fontsize=fs,wrap=True)

def arrow(ax,a,b): ax.add_patch(FancyArrowPatch(a,b,arrowstyle='->',mutation_scale=12,lw=1.2,color='#34495e'))

# 1 bagging pipeline
fig,ax=plt.subplots(figsize=(11,4.8)); ax.set_xlim(0,11); ax.set_ylim(0,5); ax.axis('off')
box(ax,(.2,2),1.4,1,'Original\ntraining data',fc='#e8f1ff')
for i,y in enumerate([3.7,2.0,.3]):
    box(ax,(2.2,y),1.5,.8,f'Bootstrap\nsample {i+1}',fc='#fff3df')
    box(ax,(5,y),1.5,.8,f'Model {i+1}',fc='#e8f7ed')
    arrow(ax,(1.6,2.5),(2.2,y+.4)); arrow(ax,(3.7,y+.4),(5,y+.4))
box(ax,(7.8,2),1.4,1,'Aggregate\npredictions',fc='#f3eaff')
for y in [4.1,2.4,.7]: arrow(ax,(6.5,y),(7.8,2.5))
box(ax,(9.7,2),1.1,1,'Final\nprediction',fc='#e8f1ff')
arrow(ax,(9.2,2.5),(9.7,2.5))
ax.set_title('Bagging: bootstrap samples, independently trained models, aggregation',fontsize=13,weight='bold')
fig.tight_layout(); fig.savefig(OUT+'/bagging_pipeline.png',dpi=180,bbox_inches='tight'); plt.close(fig)

# 2 bootstrap sample table diagram
fig,ax=plt.subplots(figsize=(9,3.7)); ax.axis('off')
cols=['Original data','Bootstrap A','Bootstrap B','Bootstrap C']
rows=[['A','A','B','E'],['B','A','C','C'],['C','C','C','A'],['D','D','E','D'],['E','E','E','E']]
t=ax.table(cellText=rows,colLabels=cols,cellLoc='center',loc='center',colWidths=[.22]*4)
t.auto_set_font_size(False); t.set_fontsize(11); t.scale(1,1.7)
for (r,c),cell in t.get_celld().items():
    if r==0: cell.set_facecolor('#dce8f8'); cell.set_text_props(weight='bold')
    elif c==0: cell.set_facecolor('#edf2f7')
    else: cell.set_facecolor('#fff6e8')
ax.set_title('Illustrative bootstrap samples: five draws with replacement',fontsize=13,weight='bold',pad=15)
fig.tight_layout(); fig.savefig(OUT+'/bootstrap_samples.png',dpi=180,bbox_inches='tight'); plt.close(fig)

# 3 variance correlation chart
M=np.arange(1,101); sig2=1
fig,ax=plt.subplots(figsize=(8.5,4.8))
for rho in [0,.25,.5,.8,1.0]:
    v=sig2*(rho+(1-rho)/M)
    ax.plot(M,v,label=fr'$\rho={rho}$',lw=2)
ax.set_xlabel('Number of models (M)'); ax.set_ylabel(r'Ensemble variance / individual variance')
ax.set_title('Averaging helps most when model errors are weakly correlated',weight='bold')
ax.grid(alpha=.25); ax.legend(ncol=3); ax.set_ylim(0,1.05)
fig.tight_layout(); fig.savefig(OUT+'/variance_correlation.png',dpi=180); plt.close(fig)

# 4 gini entropy
p=np.linspace(.001,.999,500)
g=2*p*(1-p)
h=-(p*np.log2(p)+(1-p)*np.log2(1-p))
fig,ax=plt.subplots(figsize=(8.5,4.8)); ax.plot(p,g,label='Gini impurity',lw=2.5); ax.plot(p,h,label='Entropy (bits)',lw=2.5)
ax.set_xlabel('Proportion of class 1'); ax.set_ylabel('Impurity / uncertainty')
ax.set_title('Gini impurity and entropy for binary classification',weight='bold'); ax.grid(alpha=.25); ax.legend()
fig.tight_layout(); fig.savefig(OUT+'/gini_entropy.png',dpi=180); plt.close(fig)

# 5 random forest feature sampling
fig,ax=plt.subplots(figsize=(10,5)); ax.set_xlim(0,10); ax.set_ylim(0,5); ax.axis('off')
box(ax,(.3,2),1.6,1,'Training data\n6 features',fc='#e8f1ff')
features=['Study, GPA, Sleep','Attendance, GPA, Assignment','Sleep, Study, Participation']
ys=[3.8,2.0,.2]
for i,y in enumerate(ys):
    box(ax,(2.7,y),2.1,.85,'Random candidate\nfeatures\n'+features[i],fc='#fff3df',fs=8)
    box(ax,(6,y),1.6,.85,f'Decision Tree {i+1}',fc='#e8f7ed')
    arrow(ax,(1.9,2.5),(2.7,y+.42)); arrow(ax,(4.8,y+.42),(6,y+.42))
box(ax,(8.5,2),1.2,1,'Vote /\naverage',fc='#f3eaff');
for y in [4.22,2.42,.62]: arrow(ax,(7.6,y),(8.5,2.5))
ax.set_title('Random Forest adds random feature candidates at each split',fontsize=13,weight='bold')
fig.tight_layout(); fig.savefig(OUT+'/random_feature_sampling.png',dpi=180,bbox_inches='tight'); plt.close(fig)

# 6 decision tree feature importance bar
names=['Study hours','Previous GPA','Attendance','Assignments','Sleep']
vals=[.40,.30,.18,.08,.04]
fig,ax=plt.subplots(figsize=(8.5,4.5)); ax.barh(names[::-1],vals[::-1]); ax.set_xlim(0,.45); ax.set_xlabel('Illustrative normalized importance')
ax.set_title('Example feature-importance scores (illustrative only)',weight='bold'); ax.grid(axis='x',alpha=.25)
fig.tight_layout(); fig.savefig(OUT+'/feature_importance.png',dpi=180); plt.close(fig)
