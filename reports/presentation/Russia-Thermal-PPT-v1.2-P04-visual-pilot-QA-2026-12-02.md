# Russia-Thermal PPT v1.2｜P04 机构网络图视觉样板与 QA

**日期：** 2026-12-04  
**状态：** USER_APPROVED / EDITABLE_PPTX_BUILT / LEADERSHIP_COPY_CLEANUP_DONE / WINDOWS_POWERPOINT_RENDER_PENDING  
**页面：** P04 科研机构与实验室分布  
**画布：** 1920 × 1080（16:9）  
**内容基线：** [七页样板内容合同](./Russia-Thermal-PPT-v1.2-seven-page-pilot-content-contract-2026-12-02.md)  
**视觉锚点：** P02 Editorial v2（用户已确认）

## 1. 本轮完成

- 完成P04机构网络图PNG预览和可编辑SVG源文件。
- 采用“城市由西向东排列 + 城市—机构—研究线”层级关系，而非高校排名图或重复卡片墙。
- 六个主要城市节点分别为：大诺夫哥罗德、莫斯科、叶卡捷琳堡、新西伯利亚、托木斯克、克拉斯诺亚尔斯克。
- 六个城市下方按机构和研究线分别呈现；底部另列BMSTU、UUST、ITMO、MISIS、TsAGI、PNRPU六个补充研究节点。
- 位置只表达城市的西—东顺序，明确标注“位置示意，非比例地图”；不伪造行政边界或机构精确坐标。

## 2. 内容与事实 QA

- [x] Kutateladze热物理研究所的Lab 1.3与Lab 6.6分别列示，研究主题不合并。
- [x] ICM的力学微分方程系与电子热管理研究线分别列示，不将数学建模团队与平板热管研究线合并。
- [x] TPU与TSU分别列示，未合并为同一大学或同一实验室。
- [x] MPEI与Frumkin Institute分别列示；Frumkin Institute标注为独立研究机构。
- [x] Frumkin Institute与TPU的跨机构论文/项目联系仅作文字限定，不用连线暗示合作关系。
- [x] BMSTU、UUST、ITMO、MISIS、TsAGI、PNRPU分别列示，没有把TsAGI与PNRPU合并成一个机构。
- [x] 没有用节点大小、颜色或顺序表达科研实力、排名或合作等级。
- [x] 城市按西向东排序；明确说明位置示意、非比例地图。
- [x] 本页不声称这些团队已经合作、共享数据或接受外联。

**内容合同小纠错：** 原构图合同有一句写“七个主要城市节点”，但该句后实际列出的城市名称及主要节点表均为六个城市。本页按六个城市制作，并将该处文字修正为“六个主要城市节点”；不新增未经内容合同确认的第七个城市。

## 3. 视觉 QA

- [x] 1920 × 1080，16:9。
- [x] 使用Editorial式标题层级、细分隔线和克制蓝色；没有重复圆角卡片墙。
- [x] 城市节点通过竖向线连接到对应城市研究节点；连线只表达地理归属和组织层级。
- [x] 同一机构内的不同研究线用独立文字节点呈现。
- [x] 六个补充机构在底部等权列示，不暗示排名。
- [x] PNG预览已检查；未发现明显文字溢出或页面边界裁切。
- [x] SVG XML解析通过；文字对象显式指定Microsoft YaHei。
- [ ] Microsoft PowerPoint实际打开与Windows字体渲染检查。
- [ ] 与其余样板页组合后检查整组视觉节奏。

## 4. 字体与资产说明

- SVG源文件：[`P04-institution-network.svg`](./visual-pilots/v1.2/P04-institution-network.svg)，所有文字对象显式声明`Microsoft YaHei`。
- PNG预览在当前Linux环境中使用Noto Sans CJK回退字体；仅用于审阅布局、层级和内容，不构成最终Office字体验收。
- 正式PPTX仍须对主题、每个文本Run、图表、母版、备注和表格显式指定Microsoft YaHei，并在安装该字体的Windows PowerPoint环境完成渲染检查。
- 本轮未制作SlidePoise PPTX；SVG是可编辑矢量源，PNG不是最终PPT页面资产。

## 5. 来源与核验入口

- Kutateladze Institute：[Lab 1.3官方页面](https://www.itp.nsc.ru/structura/nauchnye_porazdeleniya/13_laboratoriya_nizkotemperaturnoy_teplofiziki.html)、[Lab 6.6官方页面](https://www.itp.nsc.ru/structura/nauchnye_porazdeleniya/66_laboratoriya_intensifikacii_processov_teploobme.html)。
- ICM：[力学微分方程系](https://icm.krasn.ru/section.php?id=14)、[信息与计算建模部门](https://icm.krasn.ru/section.php?id=80)。
- ITP Ural：[研究所结构](https://itpuran.ru/index.php/about/struktura-instituta)、[人员名录](https://itpuran.ru/index.php/sotrudniki)。
- MPEI：[Heat Transfer Intensification research group](https://itf-mpei.ru/group/kuzma-kichta/)。
- NovSU：[RSF project 23-29-10187](https://rscf.ru/project/23-29-10187/)及[大学员工目录](https://www.novsu.ru/sveden/employees/)。
- TPU：[2026年3月4日学校研究报道](https://news.tpu.ru/news/novyy-podkhod-dlya-effektivnogo-okhlazhdeniya-mikrochipov-predlozhili-uchenye-tpu/)。
- TSU：[对流热质传递实验室](https://chmt.tsu.ru/)。
- BMSTU、UUST、ITMO、MISIS、TsAGI、PNRPU：研究主题按项目现有机构与能力档案记录；本页只列主题，不将其扩展为同一合作网络。

## 6. 下一步

用户已确认P04的机构层级、城市分布、信息密度和文字清晰度符合预期；领导汇报版文字清理与可编辑PPT交付已完成。下一步审阅P08可编辑PPT样板；通过后继续制作P09、P16和P18。后续均直接构建原生PowerPoint对象，PNG/PDF仅作预览。


## 7. 用户审阅与领导汇报版修订（2026-12-04）

- 用户确认当前P04版式符合预期，并明确指出机构归属/合作关系核查文字属于制作和事实审计说明，不适合放在领导投影页。
- 投影页已删除“机构归属要分清，研究关系不能画成合作关系”等制作者说明，以及对Frumkin Institute与TPU关系的防误读长句。
- 机构层级和研究主题仍在图中分别呈现；跨机构论文/项目联系、机构关系核查细节保留在Speaker Notes。
- P04已进入三页可编辑审阅包。版面中的标题、机构节点、文字、分隔线和关系层级均为独立PowerPoint对象，不是整页图片。
- 用户已确认领导汇报版P04可以接受；后续不再把制图规则或审计提醒放回投影页面。
- Windows PowerPoint实际字体渲染仍待安装微软雅黑的环境复核。
