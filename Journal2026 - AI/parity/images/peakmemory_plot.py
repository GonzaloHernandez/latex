import csv, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
rows=list(csv.DictReader(open("peakmemory_data.tsv"),delimiter="\t"))
x=[int(r["vertices"]) for r in rows]
series=[("CaDiCaL","#1baf7a","o"),("MiniSat","#eda100","s"),("Kissat","#e87ba4","^"),("NOC","#2a78d6","D"),("ZRA","#eb6834","v")]
plt.rcParams.update({"font.family":"serif","font.size":9,"axes.edgecolor":"#888","axes.linewidth":0.6,
  "xtick.color":"#444","ytick.color":"#444","axes.labelcolor":"#222","pdf.fonttype":42})
fig,ax=plt.subplots(figsize=(5.4,3.0))
for name,c,m in series:
    y=[float(r[name]) for r in rows]
    ax.plot(x,y,color=c,lw=1.6,marker=m,ms=4,markevery=3,label=name)
    if name in ("NOC","ZRA"): ax.annotate(name,(x[-1],y[-1]),xytext=(6,0),textcoords="offset points",va="center",fontsize=8.5,color="#222")
ax.set_yscale("log")
ax.set_xlabel("Number of vertices")
ax.set_ylabel("Peak memory (MB)")
ax.set_xlim(0,14600)
ax.annotate("SAT encodings",(x[-1],45000),xytext=(6,0),textcoords="offset points",va="center",fontsize=8.5,color="#222")
ax.set_xlim(0,15600)
ax.grid(True,which="major",color="#e6e6e6",lw=0.6); ax.set_axisbelow(True)
for sp in ("top","right"): ax.spines[sp].set_visible(False)
ax.legend(frameon=False,fontsize=8,ncol=5,loc="upper center",bbox_to_anchor=(0.5,1.14),handlelength=1.6)
fig.tight_layout()
fig.savefig("peakmemory_new.pdf")
