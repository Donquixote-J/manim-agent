from manim import *

class CircleToSquare(Scene):
    def construct(self):
        circle = Circle(color=BLUE, fill_opacity=0.5)   # 创建一个蓝色的圆
        square = Square(color=GREEN, fill_opacity=0.5)  # 创建一个绿色的正方形
        title = Text("Hello Manim!").to_edge(UP)        # 在画面顶部放一行字

        self.play(Write(title))                 # 动画：写出标题
        self.play(Create(circle))               # 动画：画出圆
        self.play(Transform(circle, square))    # 动画：圆变成正方形
        self.wait(1)                            # 停留 1 秒