#!/usr/bin/env python3
"""Tkinter 常用组件画廊：按 Tab 分组展示 tk / ttk 控件与对话框。"""

from __future__ import annotations

import tkinter as tk
from tkinter import colorchooser, filedialog, messagebox, simpledialog, ttk


class WidgetGalleryApp:
    """主应用：菜单栏 + Notebook 分页 + 底部状态栏。"""

    def __init__(self, root: tk.Tk) -> None:
        # 保存根窗口
        self.root = root
        # 窗口标题
        self.root.title("Tkinter 常用组件画廊")
        # 初始尺寸
        self.root.geometry("780x560")
        # 允许拉伸，方便看分栏效果
        self.root.minsize(640, 480)

        # 状态栏文案
        self.status = tk.StringVar(value="就绪：切换 Tab 浏览各组件")
        # OptionMenu 绑定变量
        self.option_var = tk.StringVar(value="苹果")
        # 画布绘图计数
        self.canvas_shape_count = 0

        # 依次搭建 UI
        self._build_menu()
        self._build_notebook()
        self._build_status_bar()

    def _set_status(self, text: str) -> None:
        # 更新底部状态栏
        self.status.set(text)

    def _build_menu(self) -> None:
        # 顶层菜单栏
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)

        # 文件菜单
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="文件", menu=file_menu)
        file_menu.add_command(label="退出", command=self.root.quit)

        # 帮助菜单
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="帮助", menu=help_menu)
        help_menu.add_command(
            label="关于",
            command=lambda: messagebox.showinfo(
                "关于",
                "Tkinter 常用组件画廊\n按 Tab 浏览 tk / ttk 控件。",
            ),
        )

    def _build_notebook(self) -> None:
        # 外层容器留边距
        outer = ttk.Frame(self.root, padding=8)
        outer.pack(fill=tk.BOTH, expand=True)

        # Tab 笔记本
        notebook = ttk.Notebook(outer)
        notebook.pack(fill=tk.BOTH, expand=True)

        # 每个 Tab：标题 + 构建函数
        tabs: list[tuple[str, str]] = [
            ("基础 tk", "_tab_basic_tk"),
            ("ttk 主题", "_tab_ttk"),
            ("选择与列表", "_tab_selection"),
            ("容器与分栏", "_tab_containers"),
            ("画布 Canvas", "_tab_canvas"),
            ("对话框", "_tab_dialogs"),
        ]
        for title, method_name in tabs:
            # 每页独立 Frame
            page = ttk.Frame(notebook, padding=12)
            notebook.add(page, text=title)
            # 调用对应构建方法
            getattr(self, method_name)(page)

    def _build_status_bar(self) -> None:
        # 底部分隔线
        ttk.Separator(self.root, orient=tk.HORIZONTAL).pack(fill=tk.X)
        # 状态文字
        ttk.Label(self.root, textvariable=self.status, padding=(8, 4)).pack(
            anchor=tk.W,
            fill=tk.X,
        )

    def _tab_basic_tk(self, parent: ttk.Frame) -> None:
        """Tab1：经典 tk 控件。"""
        ttk.Label(parent, text="经典 tk 模块控件", font=("", 14, "bold")).grid(
            row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 8)
        )

        # Label：静态文字
        tk.Label(parent, text="Label 标签").grid(row=1, column=0, sticky=tk.W, pady=4)

        # Entry：单行输入
        entry_var = tk.StringVar(value="Entry 可编辑")
        entry = tk.Entry(parent, textvariable=entry_var, width=28)
        entry.grid(row=1, column=1, sticky=tk.W, pady=4)

        # Button：点击回调
        tk.Button(
            parent,
            text="Button 按钮",
            command=lambda: self._set_status(f"Entry 内容：{entry_var.get()}"),
        ).grid(row=2, column=0, sticky=tk.W, pady=4)

        # Checkbutton：布尔选项
        check_var = tk.BooleanVar(value=True)
        tk.Checkbutton(
            parent,
            text="Checkbutton 复选框",
            variable=check_var,
            command=lambda: self._set_status(f"复选框：{check_var.get()}"),
        ).grid(row=2, column=1, sticky=tk.W, pady=4)

        # Radiobutton：互斥单选
        radio_var = tk.StringVar(value="A")
        radio_frame = tk.LabelFrame(parent, text="Radiobutton 单选", padx=8, pady=4)
        radio_frame.grid(row=3, column=0, columnspan=2, sticky=tk.EW, pady=8)
        for value in ("A", "B", "C"):
            tk.Radiobutton(
                radio_frame,
                text=value,
                variable=radio_var,
                value=value,
                command=lambda v=value: self._set_status(f"单选：{v}"),
            ).pack(side=tk.LEFT, padx=6)

        # Scale：滑块
        scale_var = tk.IntVar(value=50)
        tk.Scale(
            parent,
            from_=0,
            to=100,
            orient=tk.HORIZONTAL,
            variable=scale_var,
            length=220,
            command=lambda v: self._set_status(f"Scale 值：{int(float(v))}"),
        ).grid(row=4, column=0, columnspan=2, sticky=tk.W, pady=4)

        # Message：多行只读
        tk.Message(parent, text="Message 多行只读文本\n第二行", width=320).grid(
            row=5, column=0, columnspan=2, sticky=tk.W, pady=8
        )

        # Text + Scrollbar：多行可编辑
        text_frame = tk.LabelFrame(parent, text="Text + Scrollbar", padx=4, pady=4)
        text_frame.grid(row=6, column=0, columnspan=2, sticky=tk.EW, pady=4)
        text_scroll = tk.Scrollbar(text_frame)
        text_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        text_widget = tk.Text(text_frame, height=4, width=40, yscrollcommand=text_scroll.set)
        text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        text_scroll.config(command=text_widget.yview)
        text_widget.insert("1.0", "Text 多行编辑器\n可滚动")

        parent.columnconfigure(1, weight=1)

    def _tab_ttk(self, parent: ttk.Frame) -> None:
        """Tab2：ttk 主题控件。"""
        ttk.Label(parent, text="ttk 主题控件（跨平台风格更统一）", font=("", 14, "bold")).pack(
            anchor=tk.W, pady=(0, 8)
        )

        row1 = ttk.Frame(parent)
        row1.pack(fill=tk.X, pady=4)
        ttk.Label(row1, text="ttk.Label").pack(side=tk.LEFT)
        ttk.Entry(row1, width=20).pack(side=tk.LEFT, padx=8)
        ttk.Button(row1, text="ttk.Button", command=lambda: self._set_status("点击 ttk.Button")).pack(
            side=tk.LEFT
        )

        row2 = ttk.Frame(parent)
        row2.pack(fill=tk.X, pady=4)
        combo_var = tk.StringVar(value="北京")
        ttk.Label(row2, text="Combobox").pack(side=tk.LEFT)
        combo = ttk.Combobox(
            row2,
            textvariable=combo_var,
            values=["北京", "上海", "广州", "深圳"],
            width=12,
            state="readonly",
        )
        combo.pack(side=tk.LEFT, padx=8)
        combo.bind("<<ComboboxSelected>>", lambda _e: self._set_status(f"Combobox：{combo_var.get()}"))

        ttk_check = tk.BooleanVar(value=False)
        ttk.Checkbutton(
            row2,
            text="ttk.Checkbutton",
            variable=ttk_check,
            command=lambda: self._set_status(f"ttk 复选：{ttk_check.get()}"),
        ).pack(side=tk.LEFT, padx=8)

        row3 = ttk.LabelFrame(parent, text="ttk.Radiobutton", padding=8)
        row3.pack(fill=tk.X, pady=8)
        ttk_radio = tk.StringVar(value="x")
        for label in ("x", "y", "z"):
            ttk.Radiobutton(
                row3,
                text=label,
                variable=ttk_radio,
                value=label,
                command=lambda l=label: self._set_status(f"ttk 单选：{l}"),
            ).pack(side=tk.LEFT, padx=8)

        row4 = ttk.Frame(parent)
        row4.pack(fill=tk.X, pady=4)
        ttk.Label(row4, text="Scale").pack(side=tk.LEFT)
        ttk_scale_var = tk.DoubleVar(value=30)
        ttk.Scale(
            row4,
            from_=0,
            to=100,
            variable=ttk_scale_var,
            orient=tk.HORIZONTAL,
            length=200,
            command=lambda v: self._set_status(f"ttk.Scale：{float(v):.0f}"),
        ).pack(side=tk.LEFT, padx=8)

        row5 = ttk.Frame(parent)
        row5.pack(fill=tk.X, pady=8)
        ttk.Label(row5, text="Progressbar").pack(side=tk.LEFT)
        self.progress = ttk.Progressbar(row5, length=200, mode="determinate")
        self.progress.pack(side=tk.LEFT, padx=8)
        ttk.Button(row5, text="+10%", command=self._advance_progress).pack(side=tk.LEFT)

        ttk.Separator(parent, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=8)

        tree_frame = ttk.LabelFrame(parent, text="Treeview 表格/树", padding=4)
        tree_frame.pack(fill=tk.BOTH, expand=True, pady=4)
        columns = ("name", "role")
        tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=5)
        tree.heading("name", text="姓名")
        tree.heading("role", text="角色")
        tree.column("name", width=120)
        tree.column("role", width=120)
        for row in (("Alice", "开发"), ("Bob", "测试"), ("Carol", "设计")):
            tree.insert("", tk.END, values=row)
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        tree_scroll = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=tree.yview)
        tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        tree.configure(yscrollcommand=tree_scroll.set)

    def _advance_progress(self) -> None:
        # 进度条每次 +10，到 100 归零
        value = self.progress["value"]
        next_value = 0 if value >= 100 else value + 10
        self.progress["value"] = next_value
        self._set_status(f"Progressbar：{next_value:.0f}%")

    def _tab_selection(self, parent: ttk.Frame) -> None:
        """Tab3：列表与下拉选择。"""
        ttk.Label(parent, text="Listbox / OptionMenu / Combobox", font=("", 14, "bold")).grid(
            row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 8)
        )

        # Listbox + Scrollbar
        list_frame = ttk.LabelFrame(parent, text="Listbox 列表", padding=4)
        list_frame.grid(row=1, column=0, sticky=tk.NSEW, padx=(0, 8), pady=4)
        list_scroll = tk.Scrollbar(list_frame)
        list_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        listbox = tk.Listbox(list_frame, height=8, width=18, yscrollcommand=list_scroll.set)
        listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        list_scroll.config(command=listbox.yview)
        for fruit in ("苹果", "香蕉", "樱桃", "葡萄", "芒果", "橙子", "西瓜"):
            listbox.insert(tk.END, fruit)
        listbox.select_set(0)

        def on_list_select(_event: tk.Event) -> None:
            # 获取当前选中项
            selection = listbox.curselection()
            if selection:
                self._set_status(f"Listbox 选中：{listbox.get(selection[0])}")

        listbox.bind("<<ListboxSelect>>", on_list_select)

        right = ttk.Frame(parent)
        right.grid(row=1, column=1, sticky=tk.NW, pady=4)

        # OptionMenu：经典下拉
        option_frame = ttk.LabelFrame(right, text="OptionMenu（tk）", padding=8)
        option_frame.pack(fill=tk.X, pady=4)
        tk.OptionMenu(
            option_frame,
            self.option_var,
            "苹果",
            "香蕉",
            "樱桃",
            command=lambda v: self._set_status(f"OptionMenu：{v}"),
        ).pack()

        # 只读 Combobox
        combo_frame = ttk.LabelFrame(right, text="Combobox（ttk）", padding=8)
        combo_frame.pack(fill=tk.X, pady=4)
        city_var = tk.StringVar(value="杭州")
        city_combo = ttk.Combobox(
            combo_frame,
            textvariable=city_var,
            values=["杭州", "南京", "成都", "武汉"],
            state="readonly",
            width=14,
        )
        city_combo.pack()
        city_combo.bind("<<ComboboxSelected>>", lambda _e: self._set_status(f"城市：{city_var.get()}"))

        parent.columnconfigure(0, weight=1)
        parent.rowconfigure(1, weight=1)

    def _tab_containers(self, parent: ttk.Frame) -> None:
        """Tab4：Frame / LabelFrame / PanedWindow。"""
        ttk.Label(parent, text="容器与布局管理", font=("", 14, "bold")).pack(anchor=tk.W, pady=(0, 8))

        # LabelFrame 分组
        lf = ttk.LabelFrame(parent, text="LabelFrame 带标题边框", padding=12)
        lf.pack(fill=tk.X, pady=4)
        ttk.Label(lf, text="pack()：自上而下堆叠").pack(anchor=tk.W)
        grid_demo = ttk.Frame(lf)
        grid_demo.pack(fill=tk.X, pady=8)
        ttk.Label(grid_demo, text="grid() 演示").grid(row=0, column=0, padx=4, pady=4)
        ttk.Entry(grid_demo, width=12).grid(row=0, column=1, padx=4, pady=4)
        ttk.Button(grid_demo, text="确定").grid(row=0, column=2, padx=4, pady=4)

        # PanedWindow 可拖拽分栏
        paned = ttk.PanedWindow(parent, orient=tk.HORIZONTAL)
        paned.pack(fill=tk.BOTH, expand=True, pady=8)

        left_panel = ttk.LabelFrame(paned, text="左侧面板", padding=8)
        ttk.Label(left_panel, text="拖动中间分隔条\n调整左右宽度").pack()
        paned.add(left_panel, weight=1)

        right_panel = ttk.LabelFrame(paned, text="右侧面板", padding=8)
        ttk.Label(right_panel, text="PanedWindow 分栏").pack()
        ttk.Button(
            right_panel,
            text="place() 绝对定位按钮",
            command=lambda: self._set_status("place() 按坐标定位控件"),
        ).place(x=20, y=48)

        paned.add(right_panel, weight=2)

    def _tab_canvas(self, parent: ttk.Frame) -> None:
        """Tab5：Canvas 绑图与简单交互。"""
        ttk.Label(parent, text="Canvas 画布：绘图、叠加控件", font=("", 14, "bold")).pack(
            anchor=tk.W, pady=(0, 8)
        )

        toolbar = ttk.Frame(parent)
        toolbar.pack(fill=tk.X, pady=4)
        ttk.Button(toolbar, text="画矩形", command=lambda: self._draw_shape("rect")).pack(
            side=tk.LEFT, padx=4
        )
        ttk.Button(toolbar, text="画椭圆", command=lambda: self._draw_shape("oval")).pack(
            side=tk.LEFT, padx=4
        )
        ttk.Button(toolbar, text="画直线", command=lambda: self._draw_shape("line")).pack(
            side=tk.LEFT, padx=4
        )
        ttk.Button(toolbar, text="清空", command=self._clear_canvas).pack(side=tk.LEFT, padx=4)

        canvas_frame = ttk.Frame(parent)
        canvas_frame.pack(fill=tk.BOTH, expand=True, pady=4)
        self.canvas = tk.Canvas(canvas_frame, width=680, height=280, bg="#f8f8f8", highlightthickness=1)
        self.canvas.pack(fill=tk.BOTH, expand=True)
        # Canvas 上也可放控件
        self.canvas.create_text(340, 24, text="Canvas 文字", fill="#333", font=("", 12, "bold"))
        btn_window = ttk.Button(canvas_frame, text="Canvas 上的 Button（用 create_window）")
        self.canvas.create_window(120, 250, window=btn_window, anchor=tk.CENTER)

    def _draw_shape(self, kind: str) -> None:
        # 在画布上追加图形
        self.canvas_shape_count += 1
        offset = (self.canvas_shape_count % 8) * 30
        x1, y1 = 60 + offset, 60 + offset
        x2, y2 = x1 + 80, y1 + 50
        if kind == "rect":
            self.canvas.create_rectangle(x1, y1, x2, y2, outline="#2563eb", width=2)
            label = "矩形"
        elif kind == "oval":
            self.canvas.create_oval(x1, y1, x2, y2, outline="#16a34a", width=2)
            label = "椭圆"
        else:
            self.canvas.create_line(x1, y1, x2, y2, fill="#dc2626", width=3)
            label = "直线"
        self._set_status(f"Canvas 已画 {label}（共 {self.canvas_shape_count} 个）")

    def _clear_canvas(self) -> None:
        # 删除所有图形，保留 create_window 绑定的按钮需重建——这里只删 drawable
        self.canvas.delete("all")
        self.canvas_shape_count = 0
        self._set_status("Canvas 已清空")

    def _tab_dialogs(self, parent: ttk.Frame) -> None:
        """Tab6：系统对话框入口。"""
        ttk.Label(
            parent,
            text="tkinter 内置对话框（点击按钮触发）",
            font=("", 14, "bold"),
        ).grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 12))

        buttons: list[tuple[str, str]] = [
            ("messagebox.showinfo", self._dialog_info),
            ("messagebox.askyesno", self._dialog_yesno),
            ("filedialog.askopenfilename", self._dialog_open_file),
            ("filedialog.asksaveasfilename", self._dialog_save_file),
            ("colorchooser.askcolor", self._dialog_color),
            ("simpledialog.askstring", self._dialog_ask_string),
            ("simpledialog.askinteger", self._dialog_ask_integer),
        ]
        for index, (label, handler) in enumerate(buttons):
            ttk.Button(parent, text=label, command=handler).grid(
                row=1 + index // 2,
                column=index % 2,
                sticky=tk.W,
                padx=8,
                pady=6,
            )

        toplevel_row = 1 + (len(buttons) + 1) // 2
        ttk.Label(
            parent,
            text="Toplevel 子窗口示例",
            font=("", 12, "bold"),
        ).grid(row=toplevel_row, column=0, columnspan=2, sticky=tk.W, pady=(16, 4))
        ttk.Button(parent, text="打开 Toplevel 弹窗", command=self._open_toplevel).grid(
            row=toplevel_row + 1,
            column=0,
            sticky=tk.W,
            padx=8,
            pady=4,
        )

    def _dialog_info(self) -> None:
        messagebox.showinfo("提示", "这是 showinfo 信息框")
        self._set_status("已调用 messagebox.showinfo")

    def _dialog_yesno(self) -> None:
        result = messagebox.askyesno("确认", "是否继续？")
        self._set_status(f"askyesno 返回：{result}")

    def _dialog_open_file(self) -> None:
        path = filedialog.askopenfilename(title="选择文件")
        self._set_status(f"打开文件：{path or '（取消）'}")

    def _dialog_save_file(self) -> None:
        path = filedialog.asksaveasfilename(title="保存文件", defaultextension=".txt")
        self._set_status(f"保存路径：{path or '（取消）'}")

    def _dialog_color(self) -> None:
        result = colorchooser.askcolor(title="选颜色")
        self._set_status(f"颜色：{result[1] or '（取消）'}")

    def _dialog_ask_string(self) -> None:
        value = simpledialog.askstring("输入", "请输入昵称：", initialvalue="Freewind")
        self._set_status(f"字符串：{value!r}")

    def _dialog_ask_integer(self) -> None:
        value = simpledialog.askinteger("数字", "请输入 1~10：", minvalue=1, maxvalue=10)
        self._set_status(f"整数：{value!r}")

    def _open_toplevel(self) -> None:
        # 独立子窗口，不阻塞主窗口
        top = tk.Toplevel(self.root)
        top.title("Toplevel 子窗口")
        top.geometry("280x120")
        ttk.Label(top, text="这是 Toplevel\n模态/非模态均可配置", padding=12).pack()
        ttk.Button(top, text="关闭", command=top.destroy).pack(pady=4)
        self._set_status("已打开 Toplevel 子窗口")


def main() -> None:
    # 创建根窗口
    root = tk.Tk()
    # 初始化画廊
    WidgetGalleryApp(root)
    # 事件循环
    root.mainloop()


if __name__ == "__main__":
    main()
