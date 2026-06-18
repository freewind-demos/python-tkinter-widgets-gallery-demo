# Python Tkinter Widgets Gallery Demo

## 简介

用 `ttk.Notebook` 把 Tkinter 常用组件按 Tab 分组展示：经典 `tk` 控件、`ttk` 主题控件、列表与下拉、容器分栏、Canvas 绑图、系统对话框与 Toplevel 子窗口。

## 快速开始

### 环境要求

- Python 3.12+ 且带 Tcl/Tk（macOS 推荐 `brew install python-tk@3.13`）
- 本地图形界面（需桌面环境，非纯 SSH）

### 运行

```bash
cd python-tkinter-widgets-gallery-demo
chmod +x run.sh
./run.sh
```

## 注意事项

- macOS 若 `import tkinter` 失败，安装带 Tk 的 Python 或 `python-tk` 包。
- 文件/颜色对话框会调系统原生面板；取消时状态栏显示「取消」。
- Canvas「清空」会擦掉画布图形；演示用，不影响主窗口。

## 教程

1. **为什么用 Tab**
   Tkinter 控件多，一页塞满难读。`ttk.Notebook` 类似浏览器标签页，按类别切换，适合学习与对照文档。

2. **六个 Tab 各演示什么**
   - **基础 tk**：`Label` `Entry` `Button` `Checkbutton` `Radiobutton` `Scale` `Message` `Text`+`Scrollbar`
   - **ttk 主题**：`Label` `Entry` `Button` `Combobox` `Checkbutton` `Radiobutton` `Scale` `Progressbar` `Separator` `Treeview`
   - **选择与列表**：`Listbox` `OptionMenu` `Combobox`
   - **容器与分栏**：`LabelFrame` `Frame`（pack/grid）`PanedWindow`（可拖分栏）
   - **画布 Canvas**：`create_rectangle` / `create_oval` / `create_line` / `create_window`
   - **对话框**：`messagebox` `filedialog` `colorchooser` `simpledialog` `Toplevel`

3. **关键结构**
   - `WidgetGalleryApp` 一个类管全部 Tab 构建函数（`_tab_*`）
   - 底部 `StringVar` 状态栏反馈用户操作
   - 顶栏 `Menu` 演示菜单栏
   - 数据绑定统一用 `StringVar` / `IntVar` / `BooleanVar` / `DoubleVar`
