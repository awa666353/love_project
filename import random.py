import tkinter as tk
import random
import math

# ========== 可自定义区域 ==========

LOVE_MESSAGES = [
    "每次想到你，我的嘴角都会偷偷上扬。",
    "你出现之后，我就没再看过别人。",
    "我今天的心情是粉红色的，因为我在想你。",
    "世界上最温柔的那部分，都是你留下的痕迹。",
    "我想你了，好想好想你。",
    "有时候我不说话，其实是在偷偷想你。",
    "我希望时间慢一点，好让我多喜欢你一会儿。",
    "你的笑，是我所有心动的理由。",
    "被你喜欢，是我最幸运的事情。",
    "我也不知道为什么，看到你就会莫名开心。",
    "我已经准备好余生都喜欢你了。",
    "你知道吗？你是我所有梦里最清醒的那部分。",
    "想到你就有风，吹乱了心动。",
    "你是我的小确幸，也是大幸运。",
    "我一点都不忙，只是在想你。",
    "想和你说晚安的人，不想只是朋友。",
    "我已经喜欢你到不讲道理的程度了。",
    "每个梦里都有你，我开始期待入睡了。",
    "我不是在等消息，我是在等你。",
    "你要困了就睡吧，我帮你喜欢你。"
]

SMALL_POPUP_COUNT = 30          # 小弹窗数量
SMALL_WIDTH = 260
SMALL_HEIGHT = 90

BIG_WIDTH = 400
BIG_HEIGHT = 200

BG_COLOR = "#ffd8e4"            # 温柔粉
FG_COLOR = "#4a2b2b"            # 深棕字

MAIN_TITLE = "认真的事"
MAIN_TEXT = "我喜欢你 ❤️"

INTERVAL = 300  # 每个小弹窗出现间隔（毫秒）

# 两个弹窗中心点之间至少相隔多少像素才算“不算重叠”
MIN_DISTANCE = 140  # 你可以调：越大 -> 越分散，越小 -> 越容易靠近/重叠


class LoveApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.withdraw()  # 主窗口隐藏
        self.windows = []     # 保存所有弹窗对象，最后统一关闭
        self.positions = []   # 保存所有小弹窗的中心点，用来避免重叠

        # 屏幕尺寸
        self.screen_w = self.root.winfo_screenwidth()
        self.screen_h = self.root.winfo_screenheight()

        # 当前弹到第几个小弹窗
        self.current_index = 0

        # 开始一个个生成
        self.spawn_next_popup()

        self.root.mainloop()

    def spawn_next_popup(self):
        """按顺序一个个弹出小窗，最后弹主窗"""
        if self.current_index < SMALL_POPUP_COUNT:
            self.create_small_popup()
            self.current_index += 1
            self.root.after(INTERVAL, self.spawn_next_popup)
        else:
            # 小窗都弹完后，等一下再给大窗（仪式感）
            self.root.after(800, self.create_main_popup)

    def _too_close(self, cx, cy):
        """判断 (cx, cy) 跟已有窗口中心点是否太近"""
        for (px, py) in self.positions:
            dist = math.hypot(cx - px, cy - py)
            if dist < MIN_DISTANCE:
                return True
        return False

    def _pick_non_overlapping_position(self):
        """
        随机找一个不会太贴近旧窗口的位置
        返回 (x, y) = 小窗左上角坐标
        """

        # 允许的范围（避免直接贴到屏幕边缘）
        # 也可以直接用0和screen_w - SMALL_WIDTH，下面这个只是稍微内缩一点点
        min_x = 0
        max_x = max(0, self.screen_w - SMALL_WIDTH)
        min_y = 0
        max_y = max(0, self.screen_h - SMALL_HEIGHT)

        for _ in range(40):  # 尝试最多40次
            x = random.randint(min_x, max_x)
            y = random.randint(min_y, max_y)

            # 算这个弹窗的中心
            cx = x + SMALL_WIDTH // 2
            cy = y + SMALL_HEIGHT // 2

            if not self._too_close(cx, cy):
                # 记下这个位置的中心，避免后面弹窗压过来
                self.positions.append((cx, cy))
                return x, y

        # 如果40次都没找到不挤的位置，就不管了，最后一次随机直接用
        x = random.randint(min_x, max_x)
        y = random.randint(min_y, max_y)

        cx = x + SMALL_WIDTH // 2
        cy = y + SMALL_HEIGHT // 2
        self.positions.append((cx, cy))

        return x, y

    def create_small_popup(self):
        """创建一个随机位置的小情话弹窗（带边框）"""
        win = tk.Toplevel(self.root)
        win.title("亲爱的♡")
        win.resizable(False, False)
        win.attributes("-topmost", True)
        win.configure(bg=BG_COLOR)

        msg = random.choice(LOVE_MESSAGES)

        label = tk.Label(
            win,
            text=msg,
            bg=BG_COLOR,
            fg=FG_COLOR,
            font=("微软雅黑", 13, "bold"),
            wraplength=SMALL_WIDTH - 40,
            justify="center"
        )
        label.pack(fill="both", expand=True, padx=15, pady=10)

        # 这里用的是“随机 + 防重叠”算法
        x, y = self._pick_non_overlapping_position()

        win.geometry(f"{SMALL_WIDTH}x{SMALL_HEIGHT}+{x}+{y}")

        # 记录窗口对象，之后一键全关用
        self.windows.append(win)

    def create_main_popup(self):
        """最后的大弹窗：放中间，写'我喜欢你'，带'收到！'按钮，点一下全关"""
        win = tk.Toplevel(self.root)
        win.title(MAIN_TITLE)
        win.resizable(False, False)
        win.attributes("-topmost", True)
        win.configure(bg=BG_COLOR)

        label = tk.Label(
            win,
            text=MAIN_TEXT,
            bg=BG_COLOR,
            fg=FG_COLOR,
            font=("微软雅黑", 20, "bold"),
            justify="center"
        )
        label.pack(padx=20, pady=(25, 15))

        btn = tk.Button(
            win,
            text="收到！",
            font=("微软雅黑", 14),
            fg="white",
            bg="#e87a90",
            activebackground="#d96b80",
            activeforeground="white",
            relief="raised",
            bd=2,
            padx=20,
            pady=6,
            command=self.close_all
        )
        btn.pack(pady=(0, 20))

        # 加进列表里，方便统一关闭
        self.windows.append(win)

        # 把大弹窗摆在正中间
        x_center = (self.screen_w - BIG_WIDTH) // 2
        y_center = (self.screen_h - BIG_HEIGHT) // 2
        win.geometry(f"{BIG_WIDTH}x{BIG_HEIGHT}+{x_center}+{y_center}")

    def close_all(self):
        """点“收到！”后，所有窗口一起关闭，然后程序退出"""
        for w in self.windows:
            try:
                w.destroy()
            except:
                pass
        self.windows.clear()
        self.root.quit()


if __name__ == "__main__":
    LoveApp()
