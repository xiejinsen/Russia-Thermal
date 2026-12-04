# Russia-Thermal PPT v1.2｜P06 实验诊断能力视觉样板与 QA

**日期：** 2026-12-04  
**状态：** USER_APPROVED / EDITABLE_PPTX_BUILT / LEADERSHIP_COPY_CLEANUP_DONE / WINDOWS_POWERPOINT_RENDER_PENDING  
**页面：** P06 Kutateladze Institute Laboratory 1.3  
**画布：** 1920 × 1080（16:9）  
**内容基线：** [七页样板内容合同](./Russia-Thermal-PPT-v1.2-seven-page-pilot-content-contract-2026-12-02.md)  
**视觉锚点：** P02 Editorial v2（用户已确认）；P04 机构网络图（用户已确认）

## 1. 本轮完成

- 完成 P06 16:9 PNG 视觉预览。
- 创建可编辑 SVG 源文件：实验装置概念示意、标题、文字、流程箭头、分隔线和标注均为独立 SVG 元素。
- 页面采用实验科学 Editorial 布局：左侧为沸腾装置与双通道诊断概念图，右侧为论文观察和可量化图像特征，底部为研究流程。
- 自绘图明确标注“概念示意，非论文原图”；图中热图与反射图像均为说明性示意，不代表论文原始测量图像。
- 未绘制无原始数据支持的双峰直方图、传播曲线、热像数值或性能比较图。

## 2. 内容与事实 QA

- [x] 工质明确为 HFE-7100 与 Novec 649，不写成水。
- [x] 加热基底明确为透明蓝宝石基底。
- [x] 红外热成像与 LED 反射光学成像作为两条独立诊断路径呈现；LED 反射从透明加热基底下方进行。
- [x] CNN 仅表述为图像识别/分割辅助方法，不表述为手机端预测算法。
- [x] 论文报告的 CHF 附近干斑面积双峰特征、较大且长寿命干燥区域、不可逆干燥区域传播速率均有对应文字。
- [x] 图像分析量包括干斑密度、接触线长度、空隙率和干斑尺寸。
- [x] 未添加样本量、帧率、IoU、识别准确率或未核实的设备规格。
- [x] 页面边界明确：特定介电液体沸腾实验不等同于密封超薄铜水 VC 或手机器件验证。

## 3. 视觉 QA

- [x] 1920 × 1080，16:9。
- [x] 采用克制蓝色、浅底色、清晰标题层级和细分隔线。
- [x] 装置概念图、右侧观察、底部流程层级清晰。
- [x] 主要文字与箭头没有依赖整页位图；SVG 源中均可单独编辑。
- [x] 没有重复圆角卡片墙、评分徽章或装饰性图标墙。
- [ ] Microsoft PowerPoint 实际打开与 Windows 字体渲染检查。
- [ ] 与 P02/P04/P08/P09/P16/P18 放在一起后检查整组视觉节奏。

## 4. 字体与资产说明

- SVG 源文件：[`P06-lab13-experimental-diagnostics.svg`](./visual-pilots/v1.2/P06-lab13-experimental-diagnostics.svg)，文字对象显式指定 Microsoft YaHei。
- PNG 预览由图像生成的实验装置概念图与准确排版文字组合而成；PNG 用于审阅视觉层级和构图，不作为最终可编辑 PPT 的唯一页面资产。
- 正式 PPTX 仍须对主题、每个文本 run、图表、母版、备注和表格显式指定 Microsoft YaHei，并在安装该字体的 Windows PowerPoint 环境完成渲染检查。

## 5. 核心来源

- Surtaev, A. S., Malakhov, I. P., Perminov, P. O., Polovnikov, M. A., & Pavlenko, A. N., “Investigation of heat transfer, critical heat flux and dry spots dynamics during boiling of dielectric fluids HFE-7100 and Novec 649,” *International Journal of Heat and Mass Transfer* 255, Part 2 (2026), 127855. DOI: [10.1016/j.ijheatmasstransfer.2025.127855](https://doi.org/10.1016/j.ijheatmasstransfer.2025.127855).
- [ScienceDirect article page](https://www.sciencedirect.com/science/article/pii/S0017931025011901)：支持高速 IR 热成像与 LED 反射成像、CNN 辅助干斑量化、CHF 附近双峰面积分布及不可逆干燥区域传播速率比较。
- [Kutateladze Institute Lab 1.3 official page](https://www.itp.nsc.ru/structura/nauchnye_porazdeleniya/13_laboratoriya_nizkotemperaturnoy_teplofiziki.html)：用于核对实验室组织身份及人员名录。

## 6. 下一步

先由用户审阅 P06 的实验示意准确性、文字密度和信息层级。通过后继续制作 P08（MPEI 长期运行研究）；七页视觉样板全部通过后，再进入 SlidePoise image-to-PPTX 与可编辑性 QA。


## 7. 用户审阅与领导汇报版修订（2026-12-04）

- 用户确认P04/P06当前排版可以接受，并要求将制作说明和面向研究人员的事实核查文字从投影页面移出。
- P06投影页保留实验对象、工质、透明蓝宝石基底、双通道测量方法、论文观察、图像分析和研究流程。
- “概念示意/手机器件适用边界”等详细说明不再作为页面主文案；必要的装置属性和实验适用范围保留在Speaker Notes。
- P06已进入三页可编辑审阅包；实验装置示意中的基底、加热面、气泡、干斑、测量路径、箭头和标注为独立PowerPoint对象，整页没有图片化。
- 用户已确认领导汇报版可以接受。Windows PowerPoint实际字体渲染仍待安装微软雅黑的环境复核。
