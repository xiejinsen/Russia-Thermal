#!/usr/bin/env python3
"""Build audited v1.1 DOCX and reusable chart assets from the canonical Markdown report."""
from pathlib import Path
import csv, re, zipfile
from urllib.parse import urljoin
import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
from matplotlib.lines import Line2D
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.style import WD_STYLE_TYPE
import markdown
from bs4 import BeautifulSoup, NavigableString, Tag
from docx.opc.part import Part
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml import parse_xml

ROOT=Path(__file__).resolve().parents[1]
OFFICE_FONT="Microsoft YaHei"
SVG_NS="http://schemas.microsoft.com/office/drawing/2016/SVG/main"
R_NS="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REPORT=ROOT/"reports/russia-thermal-final-research-report-2026-12-01.md"
OUT_DOCX=ROOT/"reports/russia-thermal-final-research-report-2026-12-01-v1.1.docx"
FIG_DIR=ROOT/"reports/figures/russia-thermal-v1.1"
ZIP_OUT=ROOT/"reports/russia-thermal-report-figure-assets-v1.1.zip"
REPO_URL="https://github.com/xiejinsen/Russia-Thermal/blob/main/"
FIGURES=[]
NAVY="#102C55"; BLUE="#174478"; MID="#2473B6"; SKY="#78A9D6"
PALE="#EAF2F9"; PALE2="#F4F7FA"; INK="#243447"; GREY="#65758B"
LIGHT="#D8E0E8"; AMBER="#C58A2B"; RED="#B85C5C"; GREEN="#4E8A78"; WHITE="#FFFFFF"

def setup_plotting():
    names={f.name for f in font_manager.fontManager.ttflist}
    # Use Microsoft YaHei when installed; on Linux CI, use a CJK renderer only for
    # the PNG compatibility preview. SVG text is normalized to Microsoft YaHei below.
    family=next((n for n in [OFFICE_FONT,"WenQuanYi Micro Hei","WenQuanYi Zen Hei","Noto Sans CJK SC","SimHei","Arial Unicode MS"] if n in names),"DejaVu Sans")
    plt.rcParams.update({"font.family":family,"font.size":9,"axes.titlesize":17,"axes.labelsize":10,
        "xtick.labelsize":9,"ytick.labelsize":9,"figure.facecolor":WHITE,"axes.facecolor":WHITE,
        "savefig.facecolor":WHITE,"axes.edgecolor":LIGHT,"text.color":INK,"axes.labelcolor":INK,
        "xtick.color":GREY,"ytick.color":GREY,"svg.fonttype":"none"})

def box(ax,x,y,w,h,text,fc=PALE,ec=BLUE,fs=9,color=INK,lw=1.3,weight="normal"):
    p=FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.012,rounding_size=0.02",
        facecolor=fc,edgecolor=ec,linewidth=lw); ax.add_patch(p)
    ax.text(x+w/2,y+h/2,text,ha="center",va="center",fontsize=fs,color=color,weight=weight,wrap=True)
    return p

def arrow(ax,a,b,color=MID,lw=1.6,rad=0):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle="-|>",mutation_scale=13,linewidth=lw,
        color=color,connectionstyle=f"arc3,rad={rad}"))

def save_fig(fig,fid,title,kind,source,caveat,reuse):
    FIG_DIR.mkdir(parents=True,exist_ok=True)
    fig.savefig(FIG_DIR/f"{fid}.png",dpi=220,bbox_inches="tight",pad_inches=0.18)
    svg_path=FIG_DIR/f"{fid}.svg"
    fig.savefig(svg_path,format="svg",bbox_inches="tight",pad_inches=0.18)
    # SVG is the editable Office source: force its text family to Microsoft YaHei.
    svg_text=svg_path.read_text(encoding="utf-8")
    svg_text=re.sub(r"font-family:\s*[^;]+;", "font-family: 'Microsoft YaHei';", svg_text)
    svg_path.write_text(svg_text,encoding="utf-8")
    plt.close(fig)
    FIGURES.append({"id":fid,"title":title,"kind":kind,"png":f"{fid}.png","svg":f"{fid}.svg",
        "source_basis":source,"caveat":caveat,"ppt_reuse":reuse})

def f01():
    fig,ax=plt.subplots(figsize=(14,7.875)); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis("off")
    ax.text(.03,.94,"项目证据库覆盖：这是知识库状态，不是领域总量",fontsize=20,weight="bold",color=NAVY)
    ax.text(.03,.89,"截至 2026-12-01 · V2.1 项目台账与当前组合记录",fontsize=10,color=GREY)
    cards=[(.04,"34","俄罗斯热管理能力对象","已分类；非全国能力总量",BLUE),
           (.36,"28 / 28","能力所有者根机构","当前已识别对象均已建档",MID),
           (.68,"25 / 25","优先学术根机构","当前已识别对象均已建档",GREEN)]
    for x,n,l,note,c in cards:
        box(ax,x,.60,.28,.20,"",fc=PALE2,ec=LIGHT)
        ax.text(x+.02,.72,n,fontsize=25,weight="bold",color=c)
        ax.text(x+.02,.665,l,fontsize=10.5,weight="bold")
        ax.text(x+.02,.625,note,fontsize=8,color=GREY)
    ax.text(.04,.49,"论文与专利深读覆盖",fontsize=13,weight="bold",color=NAVY)
    for y,label,total,parts in [(.385,"论文",50,[(36,BLUE,"36 Deep Read"),(11,SKY,"11 Tier-B"),(3,AMBER,"3 Reference-Only")]),
                                (.265,"专利",17,[(16,BLUE,"16 Deep Read"),(1,AMBER,"1 Reference-Only")])]:
        ax.text(.05,y+.02,label,fontsize=10,weight="bold")
        x=.15; w=.70
        for count,c,txt in parts:
            ww=w*count/total; ax.add_patch(Rectangle((x,y),ww,.055,facecolor=c,edgecolor=WHITE))
            if ww>.09: ax.text(x+ww/2,y+.0275,txt,ha="center",va="center",fontsize=8,color=WHITE,weight="bold")
            x+=ww
        ax.text(.88,y+.02,f"{total}项",fontsize=10.5,weight="bold",color=NAVY)
    box(ax,.04,.07,.92,.10,"口径提醒：50篇论文 / 17项专利是项目已归档来源对象数；36 / 16 是深读数。\n机构覆盖为有界Atlas，不代表俄罗斯或全球的全部文献与机构。",fc=PALE,ec=LIGHT,fs=9)
    save_fig(fig,"fig-01-evidence-corpus-coverage","图01｜项目证据库覆盖与深读状态","项目统计图",
        "Russia-Thermal Q01–Q03台账、V2.1能力对象与SYN-CURRENT-PORTFOLIO；报告§2.5。",
        "项目语料状态，不是领域总量；机构覆盖为有界Atlas。",
        "适合PPT研究方法/证据覆盖页；可拆成能力、机构、论文、专利四张小图。")

def f02():
    fig,ax=plt.subplots(figsize=(14,7.875)); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis("off")
    ax.text(.03,.94,"手机热管理不是单一 SoC 散热问题",fontsize=20,weight="bold",color=NAVY)
    ax.text(.03,.89,"热源分布 → 热扩散/两相器件 → 机身结构 → 环境与用户接触；热量迁移必须连同代价一起评估",fontsize=9.5,color=GREY)
    sources=[(.03,"SoC\nCPU / GPU / NPU"),(.225,"PMIC\n电源转换"),(.42,"RF / Modem\nPA"),(.615,"充电线圈\n电池"),(.81,"显示 / 摄像头\n其他器件")]
    for x,t in sources:
        box(ax,x,.69,.16,.105,t,fc=PALE,ec=BLUE,fs=9.5,weight="bold")
        arrow(ax,(x+.08,.68),(.5,.57),color=SKY,lw=1.2,rad=(.5-x)*.2)
    box(ax,.22,.43,.56,.13,"热扩散与输运层\n石墨 / 铜扩散片 / VC-UTVC / LHP / PCM / TIM",fc="#DCEAF7",ec=MID,fs=11,weight="bold")
    arrow(ax,(.5,.42),(.5,.34),color=BLUE)
    box(ax,.22,.21,.56,.12,"终端结构层\n中框 / 后盖 / 屏幕堆叠 / 边框 / 局部隔热",fc=PALE2,ec=BLUE,fs=10.5,weight="bold")
    arrow(ax,(.5,.20),(.5,.13),color=BLUE)
    box(ax,.34,.035,.32,.075,"环境散热 + 握持/保护壳边界",fc="#EEF3F6",ec=GREY,fs=9)
    box(ax,.03,.37,.14,.20,"系统约束\n厚度 / 质量\n泵功 / 风机功耗\n制造与可靠性",fc="#FFF7E8",ec=AMBER,fs=8)
    box(ax,.83,.37,.14,.20,"用户与安全\n表面温度\n电池热隔离\n握持舒适\n折叠/弯折",fc="#FFF7E8",ec=AMBER,fs=8)
    ax.text(.5,.60,"多热源并发与热路径竞争",ha="center",fontsize=9,color=GREY)
    save_fig(fig,"fig-02-mobile-thermal-system-map","图02｜移动终端多热源与系统热路径","系统架构示意图",
        "报告§3.1–§3.3热源、热路径与系统约束归纳；非具体手机拆机图。",
        "概念系统图，不代表某一型号内部结构；热源贡献需按目标场景测量。",
        "可作为PPT系统背景图；可拆分热源、扩散层、机身边界和系统约束。")

def f03():
    rows=["A 持续 SoC 热点","B 重复突发/恢复","C SoC + PMIC/RF 并发","D 充电与电池耦合","E 折叠/柔性结构","F 表面舒适/握持","G 主动冷却净收益"]
    cols=["VC/UTVC\n热扩散","瞬态两相\n状态","多热源\nLHP","电池\n热隔离","柔性\n封装","主动\n冷却","表面温度\n空间图"]
    data=[[2,2,1,1,1,1,2],[1,2,1,0,0,0,1],[2,2,2,1,0,1,1],
          [1,1,0,2,0,0,2],[2,1,1,1,2,0,2],[1,1,0,1,1,0,2],[1,1,2,1,0,2,2]]
    fig,ax=plt.subplots(figsize=(14,7.875))
    ax.set_xlim(-.55,6.55); ax.set_ylim(6.5,-.5); ax.set_xticks(range(7)); ax.set_xticklabels(cols,fontsize=9)
    ax.set_yticks(range(7)); ax.set_yticklabels(rows,fontsize=9.5); ax.tick_params(length=0,pad=9)
    for i,row in enumerate(data):
        for j,v in enumerate(row):
            fc=BLUE if v==2 else (PALE if v==1 else WHITE); ec=BLUE if v==2 else LIGHT
            ax.add_patch(Rectangle((j-.39,i-.30),.78,.60,facecolor=fc,edgecolor=ec,linewidth=1.1))
            if v==2: ax.text(j,i,"●",ha="center",va="center",fontsize=15,color=WHITE)
            elif v==1: ax.text(j,i,"○",ha="center",va="center",fontsize=15,color=MID)
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.set_title("七类终端场景与热管理技术层的关联图",loc="left",pad=22,color=NAVY,weight="bold")
    ax.legend(handles=[Line2D([0],[0],marker="o",color="w",markerfacecolor=BLUE,markersize=9,label="主要相关"),
                       Line2D([0],[0],marker="o",color="w",markerfacecolor=PALE,markeredgecolor=MID,markersize=9,label="条件相关")],
              loc="lower center",bbox_to_anchor=(.5,-.18),ncol=2,frameon=False)
    fig.text(.03,.02,"注：定性映射，不是评分、性能排序或产品配置建议；空白表示不是该场景的主要技术层。",fontsize=8.5,color=GREY)
    save_fig(fig,"fig-03-scenario-technology-matrix","图03｜七类移动终端场景与技术层关联矩阵","定性关联矩阵",
        "报告§3.2–§3.4场景定义与技术层映射。",
        "●主要相关；○条件相关。不是量化评分或实际产品BOM。",
        "可直接拆成场景矩阵PPT；各行可单独制作专题页。")

def f04():
    labels=["微膜 UTVC 器件 A","复合网芯 UTVC","润湿图案 UTVC","微膜 UTVC 器件 B","移动 mLHP","柔性 LHP"]
    vals=[.31,.39,.40,.41,.70,.70]
    notes=["逆重力 7 W/cm²\n密封器件结果","82×58 mm\n26 W报告值","约0.4 mm密封\n不引用性能数字","逆重力 7 W/cm²\n密封器件结果","3.95 g\n90°C / 30天","90°弯曲\n非折叠寿命"]
    colors=[MID,BLUE,SKY,MID,GREEN,AMBER]
    fig,ax=plt.subplots(figsize=(14,7.875)); y=list(range(len(labels)))
    ax.barh(y,vals,color=colors,height=.58); ax.set_yticks(y); ax.set_yticklabels(labels,fontsize=9.5); ax.invert_yaxis()
    ax.set_xlabel("报告的器件厚度（mm）"); ax.set_xlim(0,1.45); ax.set_xticks([0,.1,.2,.3,.4,.5,.6,.7,.8])
    ax.grid(axis="x",color=PALE,linewidth=1); ax.set_axisbelow(True)
    for i,(v,n) in enumerate(zip(vals,notes)):
        ax.text(v/2,i,f"{v:.2f} mm",ha="center",va="center",fontsize=8,color=WHITE,weight="bold")
        ax.text(v+.018,i,n,va="center",fontsize=8,color=INK)
    ax.set_title("公开移动相关两相器件的厚度锚点",loc="left",pad=20,color=NAVY,weight="bold")
    for sp in ["top","right","left"]: ax.spines[sp].set_visible(False)
    fig.text(.03,.02,"重要边界：器件类型、尺寸、工质、测试条件和验证成熟度不同；本图只呈现厚度锚点，不构成热性能排名。",fontsize=8.5,color=GREY)
    save_fig(fig,"fig-04-mobile-two-phase-thickness","图04｜移动相关两相器件厚度锚点","定量基准图",
        "PAPER-CN-UTVC-MICROMEMBRANE-2026-001、PAPER-CN-UTVC-GEOM-001、PAPER-CN-UTVC-WP-001、PAPER-CN-AGE-004、PAPER-CN-FLEX-LHP-2026-001；报告§4.1、§4.3。",
        "厚度可比较，热性能不可直接比较；0.7 mm mLHP与柔性LHP不是UTVC。",
        "可作为PPT技术基线页；后续可补充器件截面和原论文图，但不能混排性能。")

def f05():
    rows=["IR / ML 干斑分割","内部蒸汽温度/压力","吸液芯饱和度瞬态模型","功率 + 温差 dryout observer","空间危机形态/可逆-不可逆标签","定向干燥前沿演化","微柱孔隙尺度 dryout 模型"]
    cols=["国际公开基线","中国公开基线","俄罗斯公开证据"]
    marks=[["✓ 2023 U-Net / IR","— 本轮非核心锚点","✓ 2026 IR + LED + ML"],
           ["✓ 同步 T/P 实验","— 本轮非核心锚点","—"],
           ["✓ dryout / rewet / hysteresis","△ 微柱/局部模型","—"],
           ["✓ US10788847B2","—","—"],
           ["△ 相关危机/沸腾研究","—","✓ Lab 1.3 机制标签"],
           ["—","—","✓ 毛细多孔涂层研究"],
           ["—","✓ 微柱吸液芯模型","—"]]
    fig,ax=plt.subplots(figsize=(14,7.875)); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis("off")
    ax.text(.02,.96,"P1必须面对的最强替代与剩余差异",fontsize=20,weight="bold",color=NAVY)
    ax.text(.02,.91,"按已审阅项目语料列出代表性来源；“—”表示本轮证据集未将其作为该列锚点。",fontsize=9,color=GREY)
    x0=.02; widths=[.34,.20,.20,.20]; xs=[x0]
    for w0 in widths[:-1]: xs.append(xs[-1]+w0)
    for j,h in enumerate(["能力/观测维度"]+cols):
        box(ax,xs[j],.80,widths[j]-.012,.075,h,fc=NAVY,ec=NAVY,fs=9,color=WHITE,weight="bold")
    row_h=.092
    for i,row in enumerate(rows):
        y=.80-(i+1)*row_h; box(ax,xs[0],y,widths[0]-.012,row_h-.01,row,fc=PALE2,ec=LIGHT,fs=8.5)
        for j in range(3):
            txt=marks[i][j]; yes=txt.startswith("✓")
            box(ax,xs[j+1],y,widths[j+1]-.012,row_h-.01,txt,fc=PALE if yes else WHITE,ec=MID if yes else LIGHT,fs=8.1,color=BLUE if yes else GREY)
    box(ax,.02,.035,.95,.075,"P1剩余命题不是“俄罗斯能检测 dryout”，而是：空间危机形态、可逆/不可逆状态与干燥前沿，能否在强物理模型和可观测遥测之外提供可复现的增量信息？",fc="#FFF7E8",ec=AMBER,fs=8.8,weight="bold")
    save_fig(fig,"fig-05-p1-observability-baseline-map","图05｜P1观测能力的国际/中国基线与俄罗斯剩余差异","证据对照矩阵",
        "PAPER-RU-DRY-001/002/003、PAPER-GLOBAL-DRY-TRANSIENT-001、PAPER-GLOBAL-INTERNAL-DRYOUT-001、2023 U-Net/IR研究、PATENT-GLOBAL-DRYOUT-OBS-001、PAPER-CN-DRY-003；报告§4.2、§6.1。",
        "按项目已审阅来源列举；不是完整全球文献检索，也不代表不存在未列研究。",
        "PPT可拆为“已被覆盖的能力”与“剩余可检验假设”两页。")

def f06():
    rows=["通用 dryout 观测/控制","VC 预封装老化 QA","双亲/自驱动回液 UTVC","激光分级吸液芯","气体/液滴/气剪切液膜","激光微纳表面加工","亲水/疏水图案沸腾"]
    cols=["监测/控制","可靠性/QA","吸液芯/回液","表面工艺","主动冷却"]
    marks=[[1,0,0,0,0],[0,1,0,0,0],[0,0,1,1,0],[0,0,1,1,0],[0,0,0,0,1],[0,0,0,1,0],[0,0,1,1,0]]
    fig,ax=plt.subplots(figsize=(14,7.875)); ax.set_xlim(-.5,4.5); ax.set_ylim(-.7,6.8); ax.invert_yaxis()
    ax.set_xticks(range(5)); ax.set_xticklabels(cols,fontsize=9.5); ax.set_yticks(range(7)); ax.set_yticklabels(rows,fontsize=9)
    ax.tick_params(length=0,pad=8)
    for i,row in enumerate(marks):
        for j,v in enumerate(row):
            ax.add_patch(Rectangle((j-.39,i-.28),.78,.56,facecolor=PALE if v else WHITE,edgecolor=MID if v else LIGHT,linewidth=1))
            if v: ax.text(j,i,"●",ha="center",va="center",fontsize=17,color=BLUE)
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.set_title("关键专利路线的权利要求主题映射",loc="left",pad=22,color=NAVY,weight="bold")
    fig.text(.03,.04,"来源：US10788847B2；CN120404563A；CN116989603B；CN118744276B；RU2860581C1；RU2812668C1；RU2542253C2。",fontsize=8.3,color=GREY)
    fig.text(.03,.015,"本图仅用于技术路线/权利要求主题识别，不是专利有效性、侵权判断或FTO意见。",fontsize=8.3,color=RED)
    save_fig(fig,"fig-06-patent-claim-boundary-map","图06｜专利技术路线与权利要求主题映射","专利主题矩阵",
        "报告§4.6与附录B所列7项代表性专利及项目专利Deep Read。",
        "主题映射不是权利要求逐项解释；法律状态、家族和FTO需专业复核。",
        "PPT可按监测、可靠性、吸液芯、表面工艺、主动冷却拆分。")

def f07():
    rows=["ITP SB RAS / Lab 1.3","ITP SB RAS / Lab 6.6","MPEI / N.S. Ivanov","ICM 数学建模线","ICM 电子热管理线",
          "ITP-Ural LHP","NovSU 电渗泵","TPU 表面工艺","TSU PCM/局部通道","TsAGI / PNRPU",
          "UUST 微通道","ITMO 毛细冷却","BMSTU 多孔铜芯","MISIS 热电/磁制冷"]
    cols=["机理实验","模型/方法","器件/集成","工艺/材料","系统/测试"]
    data=[[1,0,0,0,1],[1,0,0,0,1],[1,1,1,1,1],[0,1,0,0,1],[0,1,1,0,1],
          [0,1,1,0,1],[1,0,1,0,1],[1,0,0,1,1],[0,1,0,0,1],[1,0,0,0,1],
          [1,0,1,1,1],[1,0,0,0,1],[1,1,0,1,1],[0,1,0,1,0]]
    fig,ax=plt.subplots(figsize=(14,8.3)); ax.set_xlim(-.5,4.5); ax.set_ylim(-.7,len(rows)-.3); ax.invert_yaxis()
    ax.set_xticks(range(5)); ax.set_xticklabels(cols,fontsize=9); ax.set_yticks(range(len(rows))); ax.set_yticklabels(rows,fontsize=8.5)
    ax.tick_params(length=0,pad=7)
    for i,row in enumerate(data):
        for j,v in enumerate(row):
            ax.add_patch(Rectangle((j-.34,i-.25),.68,.50,facecolor=PALE if v else WHITE,edgecolor=MID if v else "#EEF1F4",linewidth=.9))
            if v: ax.text(j,i,"●",ha="center",va="center",fontsize=13,color=BLUE)
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.set_title("俄罗斯相关团队的公开能力覆盖图",loc="left",pad=20,color=NAVY,weight="bold")
    fig.text(.03,.025,"● 表示项目来源支持该类能力存在；不代表能力强度、当前团队规模、设备先进程度或手机迁移成熟度。",fontsize=8.5,color=GREY)
    save_fig(fig,"fig-07-russia-capability-map","图07｜俄罗斯科研团队能力覆盖图谱","能力覆盖矩阵",
        "报告§5.1–§5.6及对应ACTOR/CLAIM档案；ITP、MPEI、ICM、ITP-Ural、NovSU、TPU、TSU、TsAGI/PNRPU、UUST、ITMO、BMSTU、MISIS。",
        "标记表示存在公开能力证据，不是评分；机构层和具体团队层不可混为一谈。",
        "适合PPT机构能力地图；可按研究方向筛选团队，另做机构关系图。")

def f08():
    fig,ax=plt.subplots(figsize=(14,7.875)); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis("off")
    ax.text(.03,.94,"P1：从实验室真值到手机可观测增量的分阶段验证",fontsize=19,weight="bold",color=NAVY)
    steps=[("G0","窄假设\n定义增量与停止条件"),("G1","授权与数据合同\n数据范围 / 权利 / 标签"),
           ("G2","数据审计\n同步 / 重复 / 元数据"),("G3","样本外比较\nM0–M3 强基线"),
           ("G4","手机可观测桥接\n实验真值 → 产品遥测"),("G5","Stage-0 审批\n预登记指标 / 资源")]
    xs=[.03,.195,.36,.525,.69,.855]
    for i,(g,t) in enumerate(steps):
        box(ax,xs[i],.64,.13,.16,g+"\n"+t,fc=PALE if i<4 else "#FFF7E8",ec=MID if i<4 else AMBER,fs=8.2,weight="bold")
        if i<5: arrow(ax,(xs[i]+.132,.72),(xs[i+1]-.008,.72),color=BLUE,lw=1.4)
    ax.text(.03,.52,"同一产品推理输入下的对照模型",fontsize=11.5,weight="bold",color=NAVY)
    models=[("M0","常规温度/功率\n遥测或热 RC 基线"),("M1","瞬态吸液芯\n饱和度模型"),
            ("M2","沸腾/拓扑\n物理模型"),("M3","离线监督加入\n机制分辨标签")]
    mx=[.05,.285,.52,.755]
    for i,(m,t) in enumerate(models):
        box(ax,mx[i],.29,.19,.14,m+"\n"+t,fc=PALE2,ec=BLUE,fs=8.4)
        if i<3: arrow(ax,(mx[i]+.19,.36),(mx[i+1]-.008,.36),color=SKY,lw=1.2)
    box(ax,.05,.08,.90,.11,"通过条件：独立样本/批次上的可重复增量 + 明确改变验证决策；实验室 IR/光学/内部压力不得泄漏为假定的手机在线输入。",fc="#FFF7E8",ec=AMBER,fs=8.8,weight="bold")
    save_fig(fig,"fig-08-p1-validation-gates","图08｜P1分阶段验证门槛与M0–M3对照","验证路线图",
        "报告§6.1、§8.1及S5 P1 Lab-truth→Phone-observable bridge audit。",
        "G0–G5是建议验证合同，不表示已获批或已联系合作方；M3是离线监督增量假设。",
        "可拆成PPT流程页与模型对照页；适合保留为后续验证计划。")

def f09():
    fig,ax=plt.subplots(figsize=(14,7.875)); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis("off")
    ax.text(.03,.94,"P2：长期运行记录 ≠ 毛细状态前兆时间序列",fontsize=19,weight="bold",color=NAVY)
    ax.text(.03,.87,"俄罗斯 MPEI：R410A 两相热虹吸，42个月周期运行",fontsize=11,weight="bold",color=BLUE)
    ax.plot([.08,.90],[.69,.69],color=BLUE,lw=3)
    for m in [0,6,12,18,24,30,36,42]:
        x=.08+.82*m/42; ax.plot([x,x],[.665,.715],color=BLUE,lw=1.3); ax.text(x,.63,str(m),ha="center",fontsize=8,color=GREY)
    ax.text(.49,.75,"按月/周期稳态热阻测量汇总（每点为当月测试平均值）",ha="center",fontsize=8.7)
    box(ax,.75,.45,.20,.12,"运行后 SEM/EDX\n未见明显涂层侵蚀/污染",fc=PALE,ec=MID,fs=8.1)
    box(ax,.49,.45,.22,.12,"运行后毛细吸液速率\n较初始状态下降",fc="#FFF7E8",ec=AMBER,fs=8.1)
    arrow(ax,(.80,.67),(.84,.58),color=MID); arrow(ax,(.58,.67),(.60,.58),color=AMBER)
    ax.text(.05,.42,"中国更接近产品路径的对照",fontsize=11,weight="bold",color=NAVY)
    chain=[("失效机理","氧导致润湿性/毛细压力变化"),("寿命估计","氧足迹 + 加速老化模型"),
           ("生产 QA","预封装老化测试专利"),("移动尺度","0.7 mm mLHP；90°C / 30天")]
    xs=[.04,.285,.53,.775]
    for i,(h,t) in enumerate(chain):
        box(ax,xs[i],.20,.20,.13,h+"\n"+t,fc=PALE2,ec=BLUE,fs=7.9)
        if i<3: arrow(ax,(xs[i]+.20,.265),(xs[i+1]-.01,.265),color=SKY,lw=1.1)
    box(ax,.04,.045,.91,.09,"未建立：毛细吸液状态的中间时间序列、变化起点、预测提前量或在线健康指标。42个月运行不能外推为手机 VC 寿命。",fc="#FFF7E8",ec=AMBER,fs=8.6,weight="bold")
    save_fig(fig,"fig-09-p2-reliability-evidence-timeline","图09｜P2长期运行与可靠性证据时间轴","证据时间轴",
        "PAPER-RU-AGE-001；PAPER-CN-AGE-001/002/003/004；PATENT-CN-VC-AGING-001；报告§4.4、§6.2。",
        "42个月为特定R410A热虹吸运行；毛细状态主要为运行后评估；中国路线各证据装置不同。",
        "可作为PPT可靠性证据链页；保留热阻轨迹和毛细状态端点两条不同证据线。")

def f10():
    items=[
        ("P1｜Lab 1.3 失效感知","条件可行性候选","增量信息价值未测量；数据/权利未确认",GREEN),
        ("P2｜MPEI 长期可靠性","数据依赖储备","无毛细状态时间序列与预测提前量",BLUE),
        ("ICM｜基础建模","科学储备","模型方法与手机密封多孔器件存在边界",BLUE),
        ("Lab 6.6｜气剪切液膜","科学储备","极限流动机理不等于手机闭环系统",BLUE),
        ("ITP-Ural / NovSU｜LHP","WATCH","缺少匹配手机尺度与净系统预算",AMBER),
        ("TPU｜表面工艺","HOLD","缺少密封铜水亚毫米器件工艺优势证据",RED),
        ("MPEI｜有序吸液芯","HOLD","模型无原型且公式/几何待澄清",RED),
        ("TsAGI / PNRPU｜气动声学","WATCH","仅在微型风机/风道成为约束时触发",AMBER),
        ("TSU｜PCM/局部通道","辅助观察","不形成独立合作押注",GREY)]
    fig,ax=plt.subplots(figsize=(14,8.3)); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis("off")
    ax.text(.03,.95,"当前研究组合：状态由增量证据和产品迁移门槛决定",fontsize=19,weight="bold",color=NAVY)
    ax.text(.03,.90,"审计后无方向升级为手机硬件 PoC；外部接触仍未获授权。",fontsize=10,color=GREY)
    y=.83
    for name,status,why,c in items:
        box(ax,.03,y,.31,.065,name,fc=PALE2,ec=LIGHT,fs=8.2,weight="bold")
        box(ax,.36,y,.18,.065,status,fc=c,ec=c,fs=8.2,color=WHITE,weight="bold")
        box(ax,.57,y,.40,.065,why,fc=WHITE,ec=LIGHT,fs=8)
        y-=.083
    save_fig(fig,"fig-10-portfolio-decision-matrix","图10｜八个研究方向及辅助观察线的组合状态","组合决策矩阵",
        "报告§6–§7及SYN-CURRENT-PORTFOLIO；包括八个主要方向和TSU辅助观察线。",
        "状态是当前资源决策，不是机构能力排名；TSU单列为辅助观察。",
        "可用于领导汇报组合决策页；后续审计只更新状态和触发条件。")

def f11():
    fig,ax=plt.subplots(figsize=(14,7.875)); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis("off")
    ax.text(.03,.94,"证据直接性与手机迁移相关性必须分开看",fontsize=19,weight="bold",color=NAVY)
    levels=[(.05,"组织/能力背景","ORGANIZATION",PALE2),(.29,"模型/方法","MODEL_METHOD",PALE2),
            (.53,"机制直接实验","MECHANISM_DIRECT",PALE),(.77,"器件原型","DEVICE_PROTOTYPE",PALE)]
    for x,t,tag,fc in levels: box(ax,x,.68,.18,.13,t+"\n"+tag,fc=fc,ec=BLUE,fs=8.7,weight="bold")
    for x in [.24,.48,.72]: arrow(ax,(x,.745),(x+.045,.745),color=SKY)
    box(ax,.31,.43,.38,.12,"代表性手机堆叠测试\nDEVICE_DIRECT（仍非原生完整负载）",fc="#DCEAF7",ec=MID,fs=9.5,weight="bold")
    arrow(ax,(.86,.67),(.69,.55),color=BLUE,rad=.1)
    box(ax,.31,.19,.38,.12,"原生 SoC / PMIC / RF 工作负载 + 量产可靠性\n本项目尚未获得公开证据闭环",fc="#FFF7E8",ec=AMBER,fs=8.7,weight="bold")
    arrow(ax,(.50,.42),(.50,.32),color=AMBER)
    ax.text(.04,.09,"例：Lab 1.3 属于机制直接实验；MPEI 长期热虹吸属于相邻器件/长期运行证据；0.31/0.39 mm UTVC 属于器件证据；SEMI-THERM 显示堆叠属于代表性手机堆叠证据。",fontsize=8.3,color=GREY)
    save_fig(fig,"fig-11-evidence-to-phone-transfer-ladder","图11｜证据直接性与手机迁移距离阶梯","证据成熟度示意图",
        "报告§2.2、§4、§5、§6；项目证据类型分类。",
        "证据类别关系图，不是统一成熟度打分；手机堆叠测试不等于完整原生负载验证。",
        "适合PPT解释机制、器件原型和手机验证不可混为一谈。")

def f12():
    rows=[("失效感知","状态/历史是否比单一温度阈值提供增量？","P1 仅检验实验真值增量"),
          ("超薄两相器件","毛细压力、渗透率、蒸汽压降如何随厚度竞争？","微膜/复合网芯/半解析模型闭环"),
          ("长期健康状态","哪个状态变量先于性能退化且可重复测量？","P2 需要中间时间序列"),
          ("多热源/柔性封装","共享热路径与弯折循环如何影响极限和寿命？","需要手机尺度动态/疲劳验证"),
          ("主动冷却系统","泵功、噪声、体积和密封后是否仍有净收益？","必须闭合系统预算")]
    fig,ax=plt.subplots(figsize=(14,7.875)); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis("off")
    ax.text(.03,.94,"2027–2029：持续观察的问题，而非技术发布预测",fontsize=19,weight="bold",color=NAVY)
    ax.text(.03,.89,"每条观察线都必须对应一个可证伪问题与证据门槛",fontsize=10,color=GREY)
    y=.75
    for topic,q,gate in rows:
        box(ax,.03,y,.19,.11,topic,fc=PALE,ec=BLUE,fs=9.3,weight="bold")
        box(ax,.25,y,.42,.11,q,fc=PALE2,ec=LIGHT,fs=8.7)
        box(ax,.70,y,.27,.11,gate,fc="#FFF7E8",ec=AMBER,fs=8.1)
        y-=.145
    ax.text(.03,.045,"观察框架不构成市场预测、产品路线承诺或资源批准；只有出现新证据并改变工程决策时才升级。",fontsize=8.5,color=GREY)
    save_fig(fig,"fig-12-2027-2029-observation-map","图12｜2027–2029年技术观察问题与证据门槛","技术观察路线图",
        "报告§9；基于当前公开证据和研究方向的剩余问题。",
        "不是产品路线图或市场预测；观察问题需要后续证据触发。",
        "可拆成未来技术雷达/路线图PPT页；每一行可作为独立研究问题。")

def f13():
    fig,ax=plt.subplots(figsize=(14,7.875)); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis("off")
    ax.text(.03,.94,"本项目的最终判断链：从技术现象到工程决策",fontsize=20,weight="bold",color=NAVY)
    labels=[("手机场景","热源 / 时间负载"),("热路径约束","厚度 / 质量 / 接触"),("失效机理","dryout / 回液 / 老化"),
            ("俄方证据","来源 / 标签 / 数据"),("强替代基线","中国 / 国际 / 内部"),("可验证增量","样本外 / 可重复"),("决策变化","设计 / 验证 / QA")]
    xs=[.02,.16,.30,.44,.58,.72,.86]
    for i,(a,b) in enumerate(labels):
        box(ax,xs[i],.61,.12,.17,a+"\n"+b,fc=PALE if i<5 else ("#FFF7E8" if i==5 else "#E7F2ED"),
            ec=BLUE if i<5 else (AMBER if i==5 else GREEN),fs=7.8,weight="bold")
        if i<6: arrow(ax,(xs[i]+.12,.695),(xs[i+1]-.008,.695),color=SKY,lw=1.2)
    box(ax,.06,.31,.40,.13,"若没有可复现增量\n→ 保留为文献知识 / WATCH / HOLD",fc=PALE2,ec=GREY,fs=9.5)
    box(ax,.54,.31,.40,.13,"若有增量且改变工程决策\n→ 进入有界验证，并单独审批资源",fc="#E7F2ED",ec=GREEN,fs=9.5)
    arrow(ax,(.78,.60),(.74,.45),color=GREEN,rad=.08); arrow(ax,(.50,.60),(.26,.45),color=GREY,rad=-.12)
    ax.text(.05,.12,"核心原则：论文新颖性 ≠ 产品增量；机构能力 ≠ 器件成熟度；实验室真值 ≠ 手机可观测输入；专利线索 ≠ FTO结论。",fontsize=9.5,color=NAVY,weight="bold")
    save_fig(fig,"fig-13-evidence-to-decision-chain","图13｜从公开技术证据到工程决策的完整判断链","决策逻辑图",
        "报告§1.4、§2、§7、§8、§10及项目V2.1证据链架构。",
        "项目决策方法图，不代表任何方向已通过验证或获批。",
        "可作为最终PPT总结页；建议保留为项目研究方法固定图。")

def build_figures():
    setup_plotting(); FIG_DIR.mkdir(parents=True,exist_ok=True)
    for fn in [f01,f02,f03,f04,f05,f06,f07,f08,f09,f10,f11,f12,f13]: fn()
    with (FIG_DIR/"figure-register.csv").open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(FIGURES[0].keys())); w.writeheader(); w.writerows(FIGURES)
    lines=["# Russia-Thermal v1.1 Figure Asset Bank","",
      "13张独立图表/技术示意图；每张均提供高分辨率PNG（Word预览）和SVG矢量源文件（后续PPT拆分/重绘）。",
      "所有数字来自报告v1.1及项目审计记录；定性矩阵明确标注为关联/证据映射，不是性能评分。",""]
    for f in FIGURES:
        lines += [f"## {f['id']}｜{f['title']}",f"- 类型：{f['kind']}",f"- 来源：{f['source_basis']}",
          f"- 边界：{f['caveat']}",f"- PPT复用：{f['ppt_reuse']}",f"- 文件：{f['png']} / {f['svg']}",""]
    (FIG_DIR/"README.md").write_text("\n".join(lines),encoding="utf-8")
    return FIG_DIR

def set_shading(cell,fill):
    tcPr=cell._tc.get_or_add_tcPr(); shd=OxmlElement("w:shd"); shd.set(qn("w:fill"),fill); tcPr.append(shd)

def set_margins(cell,top=65,start=80,bottom=65,end=80):
    tcPr=cell._tc.get_or_add_tcPr(); mar=tcPr.first_child_found_in("w:tcMar")
    if mar is None: mar=OxmlElement("w:tcMar"); tcPr.append(mar)
    for k,v in [("top",top),("start",start),("bottom",bottom),("end",end)]:
        el=mar.find(qn("w:"+k))
        if el is None: el=OxmlElement("w:"+k); mar.append(el)
        el.set(qn("w:w"),str(v)); el.set(qn("w:type"),"dxa")

def repeat_header(row):
    pr=row._tr.get_or_add_trPr(); el=OxmlElement("w:tblHeader"); el.set(qn("w:val"),"true"); pr.append(el)

def add_page_field(p):
    r=p.add_run(); begin=OxmlElement("w:fldChar"); begin.set(qn("w:fldCharType"),"begin")
    instr=OxmlElement("w:instrText"); instr.set(qn("xml:space"),"preserve"); instr.text=" PAGE "
    end=OxmlElement("w:fldChar"); end.set(qn("w:fldCharType"),"end")
    r._r.append(begin); r._r.append(instr); r._r.append(end)

def add_link(p,text,url):
    rid=p.part.relate_to(url,"http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",is_external=True)
    h=OxmlElement("w:hyperlink"); h.set(qn("r:id"),rid); r=OxmlElement("w:r"); pr=OxmlElement("w:rPr")
    c=OxmlElement("w:color"); c.set(qn("w:val"),MID.lstrip("#")); pr.append(c)
    u=OxmlElement("w:u"); u.set(qn("w:val"),"single"); pr.append(u); r.append(pr)
    t=OxmlElement("w:t"); t.text=text; r.append(t); h.append(r); p._p.append(h)

def inline(p,node,base):
    if isinstance(node,NavigableString):
        if str(node): p.add_run(str(node))
        return
    if not isinstance(node,Tag): return
    n=node.name.lower()
    if n=="a":
        href=node.get("href",""); url=href if href.startswith(("http://","https://","mailto:")) else urljoin(base,href)
        add_link(p,node.get_text("",strip=False),url); return
    if n=="br": p.add_run().add_break(); return
    if n=="img": p.add_run("[图片略]"); return
    if n in ("strong","b","em","i","code","del","s"):
        r=p.add_run(node.get_text("",strip=False))
        if n in ("strong","b"): r.bold=True
        if n in ("em","i"): r.italic=True
        if n=="code": r.font.name="Consolas"; r.font.size=Pt(8)
        if n in ("del","s"): r.font.strike=True
        return
    for ch in node.children: inline(p,ch,base)

def set_east_asia(rpr, name=OFFICE_FONT):
    fonts=rpr.rFonts
    if fonts is None:
        fonts=OxmlElement("w:rFonts")
        rpr.insert(0,fonts)
    for key in ("ascii","hAnsi","eastAsia","cs"):
        fonts.set(qn(f"w:{key}"),name)
    for key in ("asciiTheme","hAnsiTheme","eastAsiaTheme","cstheme"):
        attr=qn(f"w:{key}")
        if fonts.get(attr) is not None:
            del fonts.attrib[attr]

def apply_document_fonts(doc):
    # Explicitly set all four Word font slots on every run, including hyperlinks,
    # fields, table content, headers and footers; remove theme-based overrides.
    def apply_root(root):
        for run in root.iter(qn("w:r")):
            rpr=run.find(qn("w:rPr"))
            if rpr is None:
                rpr=OxmlElement("w:rPr")
                run.insert(0,rpr)
            set_east_asia(rpr)
        for rpr in root.iter(qn("w:rPr")):
            set_east_asia(rpr)

    apply_root(doc.part._element)
    for section in doc.sections:
        for part in (section.header,section.footer,section.first_page_header,
                     section.first_page_footer,section.even_page_header,section.even_page_footer):
            apply_root(part._element)

    # Set all named styles, including list, hyperlink and built-in character styles.
    styles_root=doc.styles.element
    defaults=styles_root.find(qn("w:docDefaults"))
    if defaults is None:
        defaults=OxmlElement("w:docDefaults")
        styles_root.insert(0,defaults)
    rpr_default=defaults.find(qn("w:rPrDefault"))
    if rpr_default is None:
        rpr_default=OxmlElement("w:rPrDefault")
        defaults.append(rpr_default)
    default_rpr=rpr_default.find(qn("w:rPr"))
    if default_rpr is None:
        default_rpr=OxmlElement("w:rPr")
        rpr_default.append(default_rpr)
    set_east_asia(default_rpr)
    for style in styles_root.iter(qn("w:style")):
        rpr=style.find(qn("w:rPr"))
        if rpr is None:
            rpr=OxmlElement("w:rPr")
            style.append(rpr)
        set_east_asia(rpr)
    # Some built-in styles keep run properties nested under paragraph properties.
    for rpr in styles_root.iter(qn("w:rPr")):
        set_east_asia(rpr)

    # Numbering labels (bullets and ordered-list counters) may carry their own run properties.
    try:
        for rpr in doc.part.numbering_part.element.iter(qn("w:rPr")):
            set_east_asia(rpr)
    except (AttributeError, KeyError):
        pass

def add_svg_picture(doc, paragraph, png_path, svg_path, width):
    # PNG remains the Office compatibility fallback; modern Word/PowerPoint uses
    # the SVG extension whose text explicitly requests Microsoft YaHei.
    shape=paragraph.add_run().add_picture(str(png_path),width=width)
    package=doc.part.package
    partname=package.next_partname("/word/media/image%d.svg")
    svg_part=Part(partname,"image/svg+xml",svg_path.read_bytes(),package)
    svg_rid=doc.part.relate_to(svg_part,RT.IMAGE)
    blip=shape._inline.graphic.graphicData.pic.blipFill.blip
    ext_list=OxmlElement("a:extLst")
    ext=parse_xml(
        f'<a:ext xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
        f'xmlns:asvg="{SVG_NS}" xmlns:r="{R_NS}" '
        f'uri="{{96DAC541-7B7A-43D3-8B79-37D633B846F1}}">'
        f'<asvg:svgBlip r:embed="{svg_rid}"/></a:ext>'
    )
    ext_list.append(ext)
    blip.append(ext_list)
    return shape

def font_run(r,size=None,color=None,bold=None):
    r.font.name="Microsoft YaHei"
    set_east_asia(r._element.get_or_add_rPr())
    if size: r.font.size=Pt(size)
    if color: r.font.color.rgb=RGBColor.from_string(color.lstrip("#"))
    if bold is not None: r.bold=bold

def configure(doc):
    sec=doc.sections[0]; sec.page_width=Inches(8.27); sec.page_height=Inches(11.69)
    sec.top_margin=Inches(.72); sec.bottom_margin=Inches(.70); sec.left_margin=Inches(.78); sec.right_margin=Inches(.78)
    sec.header_distance=Inches(.32); sec.footer_distance=Inches(.32)
    st=doc.styles["Normal"]; st.font.name="Microsoft YaHei"; st.font.size=Pt(9.3); st.font.color.rgb=RGBColor.from_string(INK.lstrip("#"))
    set_east_asia(st._element.get_or_add_rPr())
    st.paragraph_format.space_after=Pt(4.5); st.paragraph_format.line_spacing=1.16
    for name,size,color in [("Title",25,NAVY),("Subtitle",11.5,GREY),("Heading 1",16,NAVY),("Heading 2",11.5,BLUE),("Heading 3",10,MID)]:
        s=doc.styles[name]; s.font.name="Microsoft YaHei"; s.font.size=Pt(size); s.font.bold=name!="Subtitle"
        s.font.color.rgb=RGBColor.from_string(color.lstrip("#")); set_east_asia(s._element.get_or_add_rPr())
        s.paragraph_format.space_before=Pt(12 if name=="Heading 1" else 7); s.paragraph_format.space_after=Pt(4); s.paragraph_format.keep_with_next=True
    for name,sz,col in [("Report Note",7.5,GREY),("Report Quote",9,BLUE)]:
        if name not in doc.styles:
            s=doc.styles.add_style(name,WD_STYLE_TYPE.PARAGRAPH)
        else: s=doc.styles[name]
        s.font.name="Microsoft YaHei"; s.font.size=Pt(sz); s.font.color.rgb=RGBColor.from_string(col.lstrip("#"))
        set_east_asia(s._element.get_or_add_rPr())
        s.paragraph_format.space_after=Pt(3)
    doc.styles["Report Quote"].font.italic=True
    doc.styles["Report Quote"].paragraph_format.left_indent=Inches(.22)
    h=sec.header.paragraphs[0]; h.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    font_run(h.add_run("RUSSIA-THERMAL  |  FINAL RESEARCH REPORT  |  v1.1"),7,GREY)
    f=sec.footer.paragraphs[0]; f.alignment=WD_ALIGN_PARAGRAPH.CENTER
    font_run(f.add_run("公开证据研究 · 2026-12-01    |    "),7,GREY); add_page_field(f)
    upd=OxmlElement("w:updateFields"); upd.set(qn("w:val"),"true"); doc.settings.element.append(upd)

def cover(doc):
    p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(68)
    font_run(p.add_run("RUSSIA-THERMAL  /  RESEARCH & DECISION"),9,MID,True)
    p=doc.add_paragraph(style="Title"); p.paragraph_format.space_before=Pt(24)
    p.add_run("俄罗斯热管理技术\n与科研能力综合研究报告")
    p=doc.add_paragraph(style="Subtitle"); p.paragraph_format.space_before=Pt(10)
    p.add_run("面向智能手机及紧凑型移动终端的公开证据研究、技术比较与合作决策")
    p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(26)
    font_run(p.add_run("版本  v1.1  |  内容审计修订版"),11,BLUE,True)
    for line in ["研究截止日期：2026年12月1日","研究范围：智能手机为主；折叠屏手机为次；平板及紧凑电子设备为辅助参照",
                 "项目：Russia-Thermal","性质：公开证据综合研究与决策支持"]:
        p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(6); font_run(p.add_run(line),9,GREY)
    p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(38); font_run(p.add_run("核心判断"),10,NAVY,True)
    p=doc.add_paragraph(); p.paragraph_format.left_indent=Inches(.08)
    font_run(p.add_run("以中国和国际器件/工程基线为主线，以俄罗斯少数团队的特殊实验与理论能力为补充；只有当可复现增量能够改变手机热管理设计或验证决策时，才考虑进一步合作。"),11,INK)
    p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(22)
    font_run(p.add_run("本报告不是产品规格书、实验报告、FTO法律意见或合作承诺。"),8,RED)
    doc.add_page_break()

def toc_and_figures(doc):
    p=doc.add_paragraph(style="Heading 1"); p.add_run("目录")
    p=doc.add_paragraph(); r=p.add_run()
    for tag,val in [("w:fldChar","begin"),("w:instrText",' TOC \\o "1-3" \\h \\z \\u '),("w:fldChar","separate")]:
        el=OxmlElement(tag)
        if tag=="w:fldChar": el.set(qn("w:fldCharType"),val)
        else: el.set(qn("xml:space"),"preserve"); el.text=val
        r._r.append(el)
    t=OxmlElement("w:t"); t.text="打开文档后在 Word 中更新目录字段。"; r._r.append(t)
    end=OxmlElement("w:fldChar"); end.set(qn("w:fldCharType"),"end"); r._r.append(end)
    doc.add_page_break()
    p=doc.add_paragraph(style="Heading 1"); p.add_run("图表目录")
    for f in FIGURES:
        p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(2)
        font_run(p.add_run(f"{f['id'].replace('fig-','图 ')}  {f['title'].split('｜')[-1]}"),8.2,BLUE)
    p=doc.add_paragraph(style="Report Note")
    p.add_run("图表数据口径、来源、限制和PPT复用说明见随报告提供的 Figure Asset Bank。SVG为矢量源文件；DOCX内嵌高分辨率PNG以保证兼容。")
    doc.add_page_break()

def add_figure(doc,f):
    p=doc.add_paragraph(); p.paragraph_format.keep_with_next=True; p.paragraph_format.space_before=Pt(7)
    font_run(p.add_run(f"图 {f['id'].split('-')[1]}  {f['title'].split('｜')[-1]}"),9.3,NAVY,True)
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after=Pt(1)
    add_svg_picture(doc,p,FIG_DIR/f["png"],FIG_DIR/f["svg"],Inches(6.65))
    p=doc.add_paragraph(style="Report Note"); font_run(p.add_run("来源："),7.2,GREY,True); p.add_run(f["source_basis"]+"。")
    p=doc.add_paragraph(style="Report Note"); font_run(p.add_run("边界："),7.2,RED,True); p.add_run(f["caveat"])

def add_table(doc,tag,base):
    trs=tag.find_all("tr")
    if not trs: return
    n=max(len(tr.find_all(["th","td"],recursive=False)) for tr in trs)
    if not n: return
    table=doc.add_table(rows=0,cols=n); table.alignment=WD_TABLE_ALIGNMENT.CENTER; table.autofit=False
    widths=[6.68/n]*n
    if n==3: widths=[1.28,2.45,2.95]
    elif n==4: widths=[1.05,1.35,2.15,2.13]
    elif n==5: widths=[.85,1.25,1.55,1.45,1.58]
    for ri,tr in enumerate(trs):
        cells=table.add_row().cells
        for ci,ct in enumerate(tr.find_all(["th","td"],recursive=False)):
            cell=cells[ci]; cell.width=Inches(widths[ci]); cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            set_margins(cell); cell.text=""; p=cell.paragraphs[0]; p.paragraph_format.space_after=Pt(0); p.paragraph_format.line_spacing=1
            for ch in ct.children: inline(p,ch,base)
            for run in p.runs:
                run.font.name="Microsoft YaHei"; run.font.size=Pt(7.0 if n>=4 else 7.6)
                set_east_asia(run._element.get_or_add_rPr())
            if ri==0:
                set_shading(cell,NAVY)
                for run in p.runs: run.font.bold=True; run.font.color.rgb=RGBColor(255,255,255)
            else: set_shading(cell,"F2F6FA" if ri%2 else "FFFFFF")
        if ri==0: repeat_header(table.rows[0])
    doc.add_paragraph().paragraph_format.space_after=Pt(1)

def add_list(doc,tag,base,ordered=False,level=0):
    for li in tag.find_all("li",recursive=False):
        p=doc.add_paragraph(style="List Number" if ordered else "List Bullet")
        p.paragraph_format.left_indent=Inches(.22+.17*level); p.paragraph_format.first_line_indent=Inches(-.12)
        p.paragraph_format.space_after=Pt(2.5)
        for ch in li.children:
            if isinstance(ch,Tag) and ch.name in ("ul","ol"): continue
            inline(p,ch,base)
        for nested in li.find_all(["ul","ol"],recursive=False): add_list(doc,nested,base,nested.name=="ol",level+1)

def add_block(doc,node,base):
    if not isinstance(node,Tag): return
    n=node.name.lower()
    if n in ("h1","h2","h3","h4"):
        level=min(int(n[1]),3); title=node.get_text(" ",strip=True)
        p=doc.add_paragraph(style=f"Heading {level}"); p.add_run(title)
        if level==1 and re.match(r"^\d+\.",title): p.paragraph_format.page_break_before=True
    elif n=="p":
        p=doc.add_paragraph(style="Report Quote" if node.find_parent("blockquote") else None)
        for ch in node.children: inline(p,ch,base)
    elif n=="blockquote":
        for ch in node.children:
            if isinstance(ch,Tag): add_block(doc,ch,base)
    elif n=="table": add_table(doc,node,base)
    elif n in ("ul","ol"): add_list(doc,node,base,n=="ol")
    elif n=="hr":
        p=doc.add_paragraph(); pr=p._p.get_or_add_pPr(); bd=OxmlElement("w:pBdr")
        b=OxmlElement("w:bottom"); b.set(qn("w:val"),"single"); b.set(qn("w:sz"),"5"); b.set(qn("w:color"),LIGHT.lstrip("#")); bd.append(b); pr.append(bd)
    elif n=="pre":
        p=doc.add_paragraph(); r=p.add_run(node.get_text()); r.font.name="Consolas"; r.font.size=Pt(8)
    else:
        for ch in node.children:
            if isinstance(ch,Tag): add_block(doc,ch,base)

def build_docx():
    text=REPORT.read_text(encoding="utf-8"); start=text.find("# 摘要")
    if start<0: raise RuntimeError("Missing 摘要 heading")
    soup=BeautifulSoup(markdown.markdown(text[start:],extensions=["tables","fenced_code","sane_lists"]),"html.parser")
    doc=Document(); configure(doc); cover(doc); toc_and_figures(doc)
    anchors={
      "2.5 证据库覆盖与完整性边界":["fig-01-evidence-corpus-coverage"],
      "3.3 系统目标不能被单一热指标替代":["fig-02-mobile-thermal-system-map"],
      "3.4 七类关键场景":["fig-03-scenario-technology-matrix"],
      "4.1 超薄VC/UTVC已进入器件工程竞争":["fig-04-mobile-two-phase-thickness"],
      "4.2 瞬态dryout/rewet观测与模型并非俄罗斯独有":["fig-05-p1-observability-baseline-map"],
      "4.6 专利与权利要求边界":["fig-06-patent-claim-boundary-map"],
      "5.2 代表性俄罗斯科研能力":["fig-07-russia-capability-map"],
      "6.1 P1：Failure-aware UTVC":["fig-11-evidence-to-phone-transfer-ladder"],
      "6.2 P2：MPEI长期可靠性":["fig-09-p2-reliability-evidence-timeline"],
      "7.1 当前组合":["fig-10-portfolio-decision-matrix"],
      "8.1 P1分阶段验证合同":["fig-08-p1-validation-gates"],
      "9.5 主动冷却的完整系统预算":["fig-12-2027-2029-observation-map"],
      "10.3 最终结论":["fig-13-evidence-to-decision-chain"]}
    by_id={f["id"]:f for f in FIGURES}; current=None; base=REPO_URL+"reports/"
    def figures_for_heading(title):
        return [fid for key, ids in anchors.items() if title.startswith(key) for fid in ids]
    for node in soup.contents:
        if not isinstance(node,Tag): continue
        if node.name=="h1":
            if current:
                for fid in figures_for_heading(current): add_figure(doc,by_id[fid])
                current=None
        elif node.name=="h2":
            if current:
                for fid in figures_for_heading(current): add_figure(doc,by_id[fid])
            current=node.get_text(" ",strip=True)
        add_block(doc,node,base)
    if current:
        for fid in figures_for_heading(current): add_figure(doc,by_id[fid])
    doc.core_properties.title="俄罗斯热管理技术与科研能力综合研究报告"
    doc.core_properties.subject="面向智能手机及紧凑型移动终端的公开证据研究、技术比较与合作决策"
    doc.core_properties.author="Russia-Thermal Research"
    doc.core_properties.keywords="Russia-Thermal; UTVC; thermal management; mobile SoC; evidence audit"
    apply_document_fonts(doc)
    OUT_DOCX.parent.mkdir(parents=True,exist_ok=True); doc.save(OUT_DOCX)

def make_zip():
    with zipfile.ZipFile(ZIP_OUT,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=8) as z:
        for p in FIG_DIR.rglob("*"):
            if p.is_file(): z.write(p,p.relative_to(FIG_DIR.parent))
        z.write(Path(__file__),arcname="source/build_russia_thermal_report.py")

def main():
    if not REPORT.exists(): raise FileNotFoundError(REPORT)
    build_figures(); build_docx(); make_zip()
    print(f"DOCX: {OUT_DOCX} ({OUT_DOCX.stat().st_size:,} bytes)")
    print(f"FIGURES: {len(FIGURES)} figures; {len(list(FIG_DIR.glob('*.png')))} PNG; {len(list(FIG_DIR.glob('*.svg')))} SVG")
    print(f"ZIP: {ZIP_OUT} ({ZIP_OUT.stat().st_size:,} bytes)")

if __name__=="__main__": main()
